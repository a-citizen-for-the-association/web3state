// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {Test} from "forge-std/Test.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {OfficialContractRegistry} from "../../src/core/OfficialContractRegistry.sol";
import {IOfficialContractRegistry} from "../../src/interfaces/IOfficialContractRegistry.sol";
import {ResidentLink} from "../../src/core/ResidentLink.sol";
import {RegisteredJPY} from "../../src/core/RegisteredJPY.sol";
import {Kinds} from "../../src/core/Kinds.sol";
import {CheckoutContract, CheckoutContractFactory} from "../../src/commerce/CheckoutContract.sol";
import {NoticeBoard} from "../../src/commerce/NoticeBoard.sol";

/// @notice Minimal tests for the till (story 02): item recording is a setting of the contract,
///         and payment goes directly from the customer to the shop.
contract CheckoutTest is Test {
    address soumusho = makeAddr("soumusho");
    address city = makeAddr("city");
    address bureau = makeAddr("bureau");
    address issuer = makeAddr("issuer");
    address shop = makeAddr("shop");
    address drugstore = makeAddr("drugstore");
    address customer = makeAddr("customer");
    address stranger = makeAddr("stranger");

    OfficialContractRegistry registry;
    RegisteredJPY jpy;
    CheckoutContractFactory factory;
    CheckoutContract till; // records items
    CheckoutContract plainTill; // does not

    function setUp() public {
        registry = new OfficialContractRegistry(soumusho, address(0), address(0), 100_000, 30 days, 14 days);
        IOfficialContractRegistry reg = IOfficialContractRegistry(address(registry));
        ResidentLink link = new ResidentLink("City", city, reg);
        jpy = new RegisteredJPY(issuer, address(0), reg);
        factory = new CheckoutContractFactory(reg, IERC20(address(jpy)));
        vm.startPrank(soumusho);
        registry.setRegistrar(address(link), Kinds.RESIDENT);
        registry.setRegistrar(bureau, Kinds.CORPORATION);
        registry.setRegistrar(address(factory), Kinds.FACTORY_DEPLOYED);
        vm.stopPrank();
        vm.startPrank(bureau);
        registry.register(shop);
        registry.register(drugstore);
        vm.stopPrank();
        vm.prank(city);
        link.mint(customer);
        vm.prank(issuer);
        jpy.mint(customer, 100_000);

        vm.prank(shop);
        till = factory.create(true);
        vm.prank(drugstore);
        plainTill = factory.create(false);
        vm.startPrank(customer);
        jpy.approve(address(till), type(uint256).max);
        jpy.approve(address(plainTill), type(uint256).max);
        vm.stopPrank();
    }

    function _items() internal pure returns (CheckoutContract.Item[] memory items) {
        items = new CheckoutContract.Item[](2);
        items[0] = CheckoutContract.Item(2012345000014, 2, 300);
        items[1] = CheckoutContract.Item(2100000000015, 1, 400);
    }

    function test_FactoryRegistersTillsWithTheirSetting() public view {
        assertTrue(registry.hasFlag(address(till), address(factory)));
        assertTrue(till.recordsItems());
        assertFalse(plainTill.recordsItems());
    }

    function test_OnlyCorporationsCreate() public {
        vm.prank(stranger);
        vm.expectRevert(CheckoutContractFactory.NotCorporation.selector);
        factory.create(true);
    }

    function test_RecordedBillPaysTheShopDirectly() public {
        vm.prank(shop);
        uint256 id = till.openBill(1_000, _items());
        vm.expectEmit(address(jpy));
        emit IERC20.Transfer(customer, shop, 1_000);
        vm.expectEmit(address(till));
        emit CheckoutContract.BillPaid(id, customer, 1_000);
        vm.prank(customer);
        till.pay(id);
        assertEq(jpy.balanceOf(shop), 1_000);
    }

    function test_ItemsMustAddUpWhenRecorded() public {
        vm.startPrank(shop);
        vm.expectRevert(CheckoutContract.ItemsDoNotAddUp.selector);
        till.openBill(999, _items());
        vm.expectRevert(CheckoutContract.ItemsRequired.selector);
        till.openBill(1_000, new CheckoutContract.Item[](0));
        vm.stopPrank();
    }

    function test_PlainTillRefusesItems() public {
        vm.startPrank(drugstore);
        vm.expectRevert(CheckoutContract.ItemsNotRecorded.selector);
        plainTill.openBill(1_000, _items());
        uint256 id = plainTill.openBill(1_000, new CheckoutContract.Item[](0));
        vm.stopPrank();
        vm.prank(customer);
        plainTill.pay(id);
        assertEq(jpy.balanceOf(drugstore), 1_000);
    }

    function test_OnlyShopOpensAndBillsArePaidOnce() public {
        vm.prank(stranger);
        vm.expectRevert(CheckoutContract.NotShop.selector);
        till.openBill(1_000, _items());
        vm.prank(shop);
        uint256 id = till.openBill(1_000, _items());
        vm.prank(customer);
        till.pay(id);
        vm.prank(customer);
        vm.expectRevert(CheckoutContract.InvalidState.selector);
        till.pay(id);
    }

    function test_NoticeBoardEmitsOneNoticePerRecipient() public {
        NoticeBoard board = new NoticeBoard();
        address[] memory to = new address[](2);
        to[0] = customer;
        to[1] = stranger;
        vm.expectEmit(address(board));
        emit NoticeBoard.Notice(shop, customer, keccak256("offer"), "ipfs://offer");
        vm.expectEmit(address(board));
        emit NoticeBoard.Notice(shop, stranger, keccak256("offer"), "ipfs://offer");
        vm.prank(shop);
        board.post(to, keccak256("offer"), "ipfs://offer");
    }
}
