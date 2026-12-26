// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {Test} from "forge-std/Test.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {IERC1155} from "@openzeppelin/contracts/token/ERC1155/IERC1155.sol";
import {OfficialContractRegistry} from "../../src/core/OfficialContractRegistry.sol";
import {IOfficialContractRegistry} from "../../src/interfaces/IOfficialContractRegistry.sol";
import {ResidentLink} from "../../src/core/ResidentLink.sol";
import {RegisteredJPY} from "../../src/core/RegisteredJPY.sol";
import {SuccessorMigration, IMigratableJPY} from "../../src/core/SuccessorMigration.sol";
import {Kinds} from "../../src/core/Kinds.sol";
import {RealEstateToken} from "../../src/assets/RealEstateToken.sol";
import {ShareToken} from "../../src/assets/ShareToken.sol";
import {ClearingContract} from "../../src/assets/ClearingContract.sol";
import {Institutions} from "../utils/Institutions.sol";

/// @notice Minimal tests for phase 5: real estate, shares and clearing.
contract AssetsTest is Institutions {
    address soumusho = makeAddr("soumusho");
    address city = makeAddr("city");
    address bureau = makeAddr("bureau");
    address fsa = makeAddr("fsa");
    address issuer = makeAddr("issuer");
    address house = makeAddr("clearingHouse");

    address seller = makeAddr("seller");
    address buyer = makeAddr("buyer");
    address agentS = makeAddr("agentSeller");
    address agentB = makeAddr("agentBuyer");
    address bank = makeAddr("bank");
    address corp = makeAddr("corp");
    address heir1 = makeAddr("heir1");
    address heir2 = makeAddr("heir2");
    address stranger = makeAddr("stranger");

    OfficialContractRegistry registry;
    IOfficialContractRegistry reg;
    ResidentLink link;
    RegisteredJPY jpy;
    SuccessorMigration migration;
    RealEstateToken land;
    ShareToken shares;
    ClearingContract clearing;

    function setUp() public {
        _deployInstitutions();
        registry = new OfficialContractRegistry(soumusho, address(court), address(diet), 100_000, 30 days, 14 days);
        reg = IOfficialContractRegistry(address(registry));
        link = new ResidentLink("City", city, reg);
        // The migration contract is deployed next; its address is fixed in the token (ADR 0037).
        address predictedMigration = vm.computeCreateAddress(address(this), vm.getNonce(address(this)) + 1);
        jpy = new RegisteredJPY(issuer, predictedMigration, reg);
        migration = new SuccessorMigration(soumusho, reg, IMigratableJPY(address(jpy)), 30 days);
        land = new RealEstateToken(bureau, address(migration), reg, IERC20(address(jpy)));
        shares = new ShareToken(bureau, address(migration), reg);
        clearing = new ClearingContract(IERC1155(address(shares)), IERC20(address(jpy)), house);

        vm.startPrank(soumusho);
        registry.setRegistrar(address(link), Kinds.RESIDENT);
        registry.setRegistrar(city, Kinds.RESIDENT);
        registry.setRegistrar(bureau, Kinds.CORPORATION);
        registry.setRegistrar(soumusho, Kinds.PUBLIC_CONTRACT);
        registry.setRegistrar(fsa, Kinds.FINANCIAL_VEHICLE);
        registry.register(address(land));
        migration.addAssetContract(address(land));
        migration.addAssetContract(address(shares));
        vm.stopPrank();

        vm.prank(fsa);
        registry.register(address(clearing));
        vm.prank(bureau);
        registry.register(corp);
        vm.startPrank(issuer);
        jpy.mint(buyer, 50_000_000);
        vm.stopPrank();
        vm.startPrank(bureau);
        vm.stopPrank();

        address[5] memory people = [seller, buyer, agentS, agentB, bank];
        vm.startPrank(city);
        for (uint256 i; i < people.length; ++i) {
            link.mint(people[i]);
        }
        link.mint(heir1);
        link.mint(heir2);
        vm.stopPrank();
    }

    function _one(address a) private pure returns (address[] memory arr) {
        arr = new address[](1);
        arr[0] = a;
    }

    function _mintHouse() private returns (uint256 id) {
        RealEstateToken.Parcel memory p;
        p.parcelHash = keccak256(abi.encode("1-2-3", bytes32("salt")));
        p.shareNumerator = 1;
        p.shareDenominator = 1;
        vm.prank(bureau);
        id = land.mint(seller, p, _one(agentS));
    }

    // ---------------- RealEstateToken ----------------

    function test_IndividualCannotReceiveWithoutAgent() public {
        RealEstateToken.Parcel memory p;
        p.shareNumerator = 1;
        p.shareDenominator = 1;
        vm.prank(bureau);
        vm.expectRevert(RealEstateToken.RecipientNeedsAgent.selector);
        land.mint(seller, p, new address[](0));
    }

    function test_TransferNeedsAgentApproval() public {
        uint256 id = _mintHouse();
        vm.prank(buyer);
        land.nameAgents(id, _one(agentB));
        vm.prank(seller); // a thief with only the owner's key gets this far
        vm.expectRevert(RealEstateToken.AgentApprovalMissing.selector);
        land.transferParcel(id, buyer);

        vm.prank(agentS);
        land.approveAsAgent(id, buyer);
        vm.prank(seller);
        land.transferParcel(id, buyer);
        assertEq(land.ownerOf(id), buyer);
        assertEq(land.agentsOf(id)[0], agentB);
    }

    function test_DirectTransferDisabled() public {
        uint256 id = _mintHouse();
        vm.prank(seller);
        vm.expectRevert(RealEstateToken.DirectTransferDisabled.selector);
        land.transferFrom(seller, buyer, id);
    }

    function test_AtomicSettlement() public {
        uint256 id = _mintHouse();
        vm.prank(buyer);
        land.nameAgents(id, _one(agentB));
        vm.prank(agentS);
        land.approveAsAgent(id, buyer);
        uint256[] memory ids = new uint256[](1);
        ids[0] = id;
        vm.startPrank(buyer);
        jpy.approve(address(land), 30_000_000);
        uint256 sid = land.openSettlement(seller, ids, 30_000_000, uint64(block.timestamp + 7 days));
        vm.stopPrank();
        vm.prank(seller);
        land.settle(sid);
        assertEq(land.ownerOf(id), buyer);
        assertEq(jpy.balanceOf(seller), 30_000_000);
    }

    function test_LienBlocksUntilLenderConsents() public {
        uint256 id = _mintHouse();
        vm.prank(agentS);
        land.approveAsAgent(id, bank); // owner's agent approves the mortgage
        vm.prank(bank);
        land.setLien(id, keccak256("mortgage"));

        vm.prank(buyer);
        land.nameAgents(id, _one(agentB));
        vm.prank(agentS);
        land.approveAsAgent(id, buyer);
        vm.prank(seller);
        vm.expectRevert(RealEstateToken.LenderConsentMissing.selector);
        land.transferParcel(id, buyer);
        vm.prank(bank);
        land.consentAsLender(id, buyer);
        vm.prank(seller);
        land.transferParcel(id, buyer);
    }

    function test_ForeclosureClearsLien() public {
        uint256 id = _mintHouse();
        vm.prank(agentS);
        land.approveAsAgent(id, bank);
        vm.prank(bank);
        land.setLien(id, keccak256("mortgage"));
        // The bureau alone cannot move anyone's property (ADR 0038).
        vm.prank(bureau);
        vm.expectRevert(RealEstateToken.NotCourt.selector);
        land.forceTransfer(id, buyer, keccak256("court-order"), keccak256("Foreclosure"), _one(agentB));
        _judge(
            address(land),
            abi.encodeCall(
                land.forceTransfer, (id, buyer, keccak256("court-order"), keccak256("Foreclosure"), _one(agentB))
            )
        );
        (,,,, address lender,) = land.parcels(id);
        assertEq(lender, address(0));
        assertEq(land.ownerOf(id), buyer);
    }

    function test_DeathFreezesLandUntilHeavyPathSplitsShares() public {
        uint256 id = _mintHouse();
        vm.prank(city);
        link.burn(seller); // death
        vm.prank(agentS);
        land.approveAsAgent(id, buyer);
        vm.prank(seller); // a relative holding the key
        vm.expectRevert(RealEstateToken.HolderInactive.selector);
        land.transferParcel(id, buyer);

        address[] memory heirs = new address[](2);
        heirs[0] = heir1;
        heirs[1] = heir2;
        uint16[] memory bps = new uint16[](2);
        bps[0] = 5_000;
        bps[1] = 5_000;
        address[][] memory agents = new address[][](2);
        agents[0] = _one(agentB);
        agents[1] = _one(agentS);
        vm.prank(city);
        uint256 pid = migration.propose(seller, heirs, bps, abi.encode(agents));
        _judge(address(migration), abi.encodeCall(migration.approve, (pid)));
        vm.warp(block.timestamp + 30 days);
        migration.execute(pid);
        assertEq(land.balanceOf(heir1), 1);
        assertEq(land.balanceOf(heir2), 1);
        (, uint32 num, uint32 den,,,) = land.parcels(land.tokenOfOwnerByIndex(heir1, 0));
        assertEq(uint256(num) * 2, den); // a one-half share
        (, uint32 num2, uint32 den2,,,) = land.parcels(land.tokenOfOwnerByIndex(heir2, 0));
        assertEq(uint256(num2) * 2, den2); // the second heir's half does not compound the first
    }

    // ---------------- Division by asset (ADR 0041) ----------------

    function _deceasedWithEstate() private returns (uint256 houseId, uint256 classId) {
        houseId = _mintHouse();
        vm.prank(bureau);
        classId = shares.createClass(corp, false);
        vm.prank(corp);
        shares.issue(classId, seller, 1_000, keccak256("resolution"));
        vm.prank(issuer);
        jpy.mint(seller, 10_000_000);
        vm.prank(city);
        link.burn(seller); // death
    }

    function _two() private view returns (address[] memory heirs, address[][] memory agents) {
        heirs = new address[](2);
        heirs[0] = heir1;
        heirs[1] = heir2;
        agents = new address[][](2);
        agents[0] = _one(agentB);
        agents[1] = _one(agentS);
    }

    function test_DivisionByAssetGivesEachAssetToItsHeir() public {
        (uint256 houseId, uint256 classId) = _deceasedWithEstate();
        (address[] memory heirs, address[][] memory agents) = _two();
        uint16[] memory jpyBps = new uint16[](2);
        jpyBps[0] = 4_000;
        jpyBps[1] = 6_000;
        uint16[] memory assetBps = new uint16[](4); // [land: heir1, heir2, shares: heir1, heir2]
        assetBps[0] = 10_000;
        assetBps[3] = 10_000;
        vm.prank(city);
        uint256 pid = migration.proposeDivided(seller, heirs, jpyBps, assetBps, abi.encode(agents));
        _judge(address(migration), abi.encodeCall(migration.approve, (pid)));
        vm.warp(block.timestamp + 30 days);
        migration.execute(pid);
        assertEq(land.ownerOf(houseId), heir1); // the house moves whole, not split
        assertEq(land.balanceOf(heir2), 0);
        assertEq(shares.balanceOf(heir2, classId), 1_000);
        assertEq(shares.balanceOf(heir1, classId), 0);
        assertEq(jpy.balanceOf(heir1), 4_000_000);
        assertEq(jpy.balanceOf(heir2), 6_000_000);
    }

    function test_DivisionByAssetRejectsBadShares() public {
        _deceasedWithEstate();
        (address[] memory heirs, address[][] memory agents) = _two();
        uint16[] memory jpyBps = new uint16[](2);
        jpyBps[0] = 5_000;
        jpyBps[1] = 5_000;
        uint16[] memory wrongLength = new uint16[](2);
        wrongLength[0] = 10_000;
        vm.startPrank(city);
        vm.expectRevert(SuccessorMigration.BadShares.selector);
        migration.proposeDivided(seller, heirs, jpyBps, wrongLength, abi.encode(agents));
        uint16[] memory notWhole = new uint16[](4);
        notWhole[0] = 5_000;
        notWhole[2] = 10_000;
        vm.expectRevert(SuccessorMigration.BadShares.selector);
        migration.proposeDivided(seller, heirs, jpyBps, notWhole, abi.encode(agents));
        vm.stopPrank();
    }

    // ---------------- ShareToken ----------------

    function _class(bool restricted) private returns (uint256 classId) {
        vm.prank(bureau);
        classId = shares.createClass(corp, restricted);
        vm.prank(corp);
        shares.issue(classId, seller, 1_000, keccak256("resolution"));
    }

    function test_OnlyCorporationIssuesAndHoldersMustBeEligible() public {
        uint256 classId = _class(false);
        vm.prank(stranger);
        vm.expectRevert(ShareToken.NotCorporation.selector);
        shares.issue(classId, stranger, 1, "");
        vm.prank(seller);
        vm.expectRevert(abi.encodeWithSelector(ShareToken.NotEligibleHolder.selector, stranger));
        shares.safeTransferFrom(seller, stranger, classId, 1, "");
    }

    function test_RestrictedClassNeedsApproval() public {
        uint256 classId = _class(true);
        vm.prank(seller);
        vm.expectRevert(ShareToken.RestrictedTransferNotApproved.selector);
        shares.safeTransferFrom(seller, buyer, classId, 10, "");
        vm.prank(corp);
        shares.approveRestrictedTransfer(classId, seller, buyer, 10);
        vm.prank(seller);
        shares.safeTransferFrom(seller, buyer, classId, 10, "");
    }

    function test_OperatorApprovalLapsesOnSuspension() public {
        _class(false);
        vm.prank(seller);
        shares.setApprovalForAll(address(clearing), true);
        assertTrue(shares.isApprovedForAll(seller, address(clearing)));
        vm.prank(city);
        registry.suspend(seller);
        assertFalse(shares.isApprovedForAll(seller, address(clearing)));
    }

    function test_ClearingIsolatesFailedDelivery() public {
        uint256 classId = _class(false);
        vm.prank(seller);
        shares.setApprovalForAll(address(clearing), true);
        vm.prank(buyer);
        jpy.approve(address(clearing), 1_000_000);

        ClearingContract.ShareMove[] memory sm = new ClearingContract.ShareMove[](2);
        sm[0] = ClearingContract.ShareMove(seller, buyer, classId, 100);
        sm[1] = ClearingContract.ShareMove(seller, stranger, classId, 50); // not eligible: fails alone
        ClearingContract.MoneyMove[] memory mm = new ClearingContract.MoneyMove[](1);
        mm[0] = ClearingContract.MoneyMove(buyer, seller, 150_000);
        vm.prank(house);
        clearing.settle(sm, mm);

        assertEq(shares.balanceOf(buyer, classId), 100);
        assertEq(jpy.balanceOf(seller), 150_000);
        assertEq(shares.balanceOf(address(clearing), classId), 50); // pending retry

        vm.prank(city);
        link.mint(stranger); // becomes eligible
        vm.prank(house);
        clearing.retryShares(0);
        assertEq(shares.balanceOf(stranger, classId), 50);
    }
}
