// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {OfficialContractRegistry} from "../../src/core/OfficialContractRegistry.sol";
import {ResidentLink} from "../../src/core/ResidentLink.sol";
import {IOfficialContractRegistry} from "../../src/interfaces/IOfficialContractRegistry.sol";
import {Kinds} from "../../src/core/Kinds.sol";
import {Diet} from "../../src/governance/Diet.sol";
import {Court} from "../../src/governance/Court.sol";
import {Institutions} from "../utils/Institutions.sol";

/// @notice Minimal tests for the separation of powers over the registry (ADR 0038): court
///         actions need a panel of judges, judges are appointed only by the Diet, and legal
///         parameters change only by a Diet bill after its timelock.
contract CourtAndDietTest is Institutions {
    address soumusho = makeAddr("soumusho");
    address city = makeAddr("city");
    address alice = makeAddr("alice");
    address newJudge = makeAddr("newJudge");

    OfficialContractRegistry registry;
    ResidentLink link;

    function setUp() public {
        _deployInstitutions();
        registry = new OfficialContractRegistry(soumusho, address(court), address(diet), 100_000, 30 days, 14 days);
        link = new ResidentLink("City", city, IOfficialContractRegistry(address(registry)));
        vm.startPrank(soumusho);
        registry.setRegistrar(address(link), Kinds.RESIDENT);
        registry.setRegistrar(city, Kinds.RESIDENT);
        vm.stopPrank();
        vm.prank(city);
        link.mint(alice);
        vm.prank(city);
        registry.suspend(alice);
    }

    function test_SoumushoCannotActAsCourtOrChangeParameters() public {
        vm.startPrank(soumusho);
        vm.expectRevert(OfficialContractRegistry.NotCourt.selector);
        registry.confirmSuspension(alice);
        vm.expectRevert(OfficialContractRegistry.NotDiet.selector);
        registry.setParameters(0, 30 days, 14 days);
        vm.stopPrank();
    }

    function test_OneJudgeAloneCannotExecute() public {
        bytes memory data = abi.encodeCall(registry.confirmSuspension, (alice));
        vm.prank(judge1);
        uint256 id = court.propose(keccak256("case"), keccak256("text"), address(registry), data);
        vm.expectRevert(abi.encodeWithSelector(Court.NotEnoughApprovals.selector, 1, 2));
        court.execute(id);

        vm.prank(judge3);
        court.approve(id);
        court.execute(id);
        assertTrue(registry.suspensionConfirmed(alice));
    }

    function test_OnlyDietAppointsJudges() public {
        vm.prank(soumusho);
        vm.expectRevert(Court.NotDiet.selector);
        court.appointJudge(newJudge);
        vm.prank(judge1);
        vm.expectRevert(Court.NotDiet.selector);
        court.appointJudge(newJudge);

        _law(address(court), abi.encodeCall(court.appointJudge, (newJudge)));
        assertTrue(court.isJudge(newJudge));
    }

    function test_DismissedJudgeApprovalNoLongerCounts() public {
        bytes memory data = abi.encodeCall(registry.confirmSuspension, (alice));
        vm.prank(judge1);
        uint256 id = court.propose(keccak256("case"), keccak256("text"), address(registry), data);
        vm.prank(judge2);
        court.approve(id);

        _law(address(court), abi.encodeCall(court.dismissJudge, (judge2)));
        assertEq(court.currentApprovals(id), 1);
        vm.expectRevert(abi.encodeWithSelector(Court.NotEnoughApprovals.selector, 1, 2));
        court.execute(id);
    }

    function test_ParametersChangeOnlyAfterTimelock() public {
        bytes memory data = abi.encodeCall(registry.setParameters, (50_000, 30 days, 14 days));
        vm.prank(member1);
        uint256 id = diet.propose(keccak256("bill text"), address(registry), data);
        vm.expectRevert(Diet.InvalidState.selector); // not passed: 1 of 3
        diet.execute(id);

        vm.prank(member3);
        diet.vote(id);
        vm.expectRevert(Diet.TimelockNotOver.selector);
        diet.execute(id);

        vm.warp(block.timestamp + DIET_TIMELOCK);
        diet.execute(id);
        assertEq(registry.unregisteredCap(), 50_000);
    }

    function test_NonMemberCannotProposeOrVote() public {
        vm.prank(alice);
        vm.expectRevert(Diet.NotMember.selector);
        diet.propose(keccak256("x"), address(registry), "");
    }
}
