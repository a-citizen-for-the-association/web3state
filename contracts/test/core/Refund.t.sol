// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {Test} from "forge-std/Test.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {OfficialContractRegistry} from "../../src/core/OfficialContractRegistry.sol";
import {IOfficialContractRegistry} from "../../src/interfaces/IOfficialContractRegistry.sol";
import {ResidentLink} from "../../src/core/ResidentLink.sol";
import {RegisteredJPY} from "../../src/core/RegisteredJPY.sol";
import {Kinds} from "../../src/core/Kinds.sol";
import {RefundContract, RefundContractFactory} from "../../src/commerce/RefundContract.sol";

/// @notice Minimal tests for the refund contract (story 01): refunds are paid from a contract
///         the refund factory registered, so they are recognisable from public data.
contract RefundTest is Test {
    address soumusho = makeAddr("soumusho");
    address city = makeAddr("city");
    address bureau = makeAddr("bureau");
    address issuer = makeAddr("issuer");
    address shop = makeAddr("shop");
    address customer = makeAddr("customer");
    address stranger = makeAddr("stranger");

    OfficialContractRegistry registry;
    RegisteredJPY jpy;
    RefundContractFactory factory;
    RefundContract desk;

    function setUp() public {
        registry = new OfficialContractRegistry(soumusho, address(0), address(0), 100_000, 30 days, 14 days);
        IOfficialContractRegistry reg = IOfficialContractRegistry(address(registry));
        ResidentLink link = new ResidentLink("City", city, reg);
        jpy = new RegisteredJPY(issuer, address(0), reg);
        factory = new RefundContractFactory(reg, IERC20(address(jpy)));
        vm.startPrank(soumusho);
        registry.setRegistrar(address(link), Kinds.RESIDENT);
        registry.setRegistrar(bureau, Kinds.CORPORATION);
        registry.setRegistrar(address(factory), Kinds.FACTORY_DEPLOYED);
        vm.stopPrank();
        vm.prank(bureau);
        registry.register(shop);
        vm.prank(city);
        link.mint(customer);
        vm.startPrank(issuer);
        jpy.mint(shop, 1_000_000);
        vm.stopPrank();

        vm.startPrank(shop);
        desk = factory.create();
        jpy.approve(address(desk), type(uint256).max);
        vm.stopPrank();
    }

    function test_FactoryRegistersTheDesk() public view {
        assertTrue(registry.hasFlag(address(desk), address(factory)));
        assertEq(factory.refundContractOf(shop), address(desk));
    }

    function test_OnlyCorporationsCreate() public {
        vm.prank(stranger);
        vm.expectRevert(RefundContractFactory.NotCorporation.selector);
        factory.create();
    }

    function test_AcceptedRefundIsPaidFromTheDesk() public {
        vm.prank(customer);
        uint256 id = desk.request(keccak256("purchase-tx"), 5_000);
        vm.expectEmit(address(jpy));
        emit IERC20.Transfer(address(desk), customer, 5_000);
        vm.prank(shop);
        desk.accept(id);
        assertEq(jpy.balanceOf(customer), 5_000);
        assertEq(jpy.balanceOf(shop), 995_000);
        assertEq(jpy.balanceOf(address(desk)), 0);
    }

    function test_OnlyShopDecidesAndOnlyOnce() public {
        vm.prank(customer);
        uint256 id = desk.request(keccak256("purchase-tx"), 5_000);
        vm.prank(customer);
        vm.expectRevert(RefundContract.NotShop.selector);
        desk.accept(id);
        vm.prank(shop);
        desk.reject(id, keccak256("not ours"));
        vm.prank(shop);
        vm.expectRevert(RefundContract.InvalidState.selector);
        desk.accept(id);
    }
}
