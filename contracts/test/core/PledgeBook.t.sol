// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {Test} from "forge-std/Test.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {OfficialContractRegistry} from "../../src/core/OfficialContractRegistry.sol";
import {IOfficialContractRegistry} from "../../src/interfaces/IOfficialContractRegistry.sol";
import {ResidentLink} from "../../src/core/ResidentLink.sol";
import {RegisteredJPY} from "../../src/core/RegisteredJPY.sol";
import {Kinds} from "../../src/core/Kinds.sol";
import {PledgeBook} from "../../src/commerce/PledgeBook.sol";

/// @notice Standing monthly gifts (story 06).
contract PledgeBookTest is Test {
    address soumusho = makeAddr("soumusho");
    address city = makeAddr("city");
    address issuer = makeAddr("issuer");
    address alice = makeAddr("alice");
    address bob = makeAddr("bob");
    address stranger = makeAddr("stranger");
    address abroad = makeAddr("communityAbroad"); // unregistered

    OfficialContractRegistry registry;
    RegisteredJPY jpy;
    PledgeBook book;

    function setUp() public {
        vm.warp(1_798_729_200 + 4 days); // 2027-01-05 JST
        registry = new OfficialContractRegistry(soumusho, address(0), address(0), 100_000, 30 days, 14 days);
        IOfficialContractRegistry reg = IOfficialContractRegistry(address(registry));
        ResidentLink link = new ResidentLink("City", city, reg);
        jpy = new RegisteredJPY(issuer, address(0), reg);
        book = new PledgeBook(IERC20(address(jpy)), reg);
        vm.prank(soumusho);
        registry.setRegistrar(address(link), Kinds.RESIDENT);
        vm.startPrank(city);
        link.mint(alice);
        link.mint(bob);
        vm.stopPrank();
        vm.startPrank(issuer);
        jpy.mint(alice, 50_000);
        jpy.mint(bob, 50_000);
        vm.stopPrank();
    }

    function _pledge(address who, uint128 monthly) private returns (uint256 id) {
        vm.startPrank(who);
        jpy.approve(address(book), type(uint256).max);
        id = book.pledge(abroad, monthly);
        vm.stopPrank();
    }

    function _ids(uint256 a, uint256 b) private pure returns (uint256[] memory ids) {
        ids = new uint256[](2);
        ids[0] = a;
        ids[1] = b;
    }

    function test_OnlyResidentsPledgeOncePerRecipient() public {
        vm.prank(stranger);
        vm.expectRevert(PledgeBook.NotResident.selector);
        book.pledge(abroad, 1_000);
        _pledge(alice, 1_000);
        vm.prank(alice);
        vm.expectRevert(PledgeBook.AlreadyPledged.selector);
        book.pledge(abroad, 1_000);
    }

    function test_CollectedOncePerMonthFromTheMembersOwnAddress() public {
        uint256 a = _pledge(alice, 1_000);
        uint256 b = _pledge(bob, 1_000);
        book.collect(_ids(a, b));
        book.collect(_ids(a, b)); // same month: nothing more
        assertEq(jpy.balanceOf(abroad), 2_000);
        assertEq(jpy.sentToUnregistered(alice, jpy.currentPeriod()), 1_000); // the cap counts per person
        vm.warp(block.timestamp + 31 days);
        book.collect(_ids(a, b));
        assertEq(jpy.balanceOf(abroad), 4_000);
    }

    function test_CancelStopsAndFailuresDoNotBlockOthers() public {
        uint256 a = _pledge(alice, 1_000);
        uint256 b = _pledge(bob, 200_000); // above the cap to an unregistered address
        vm.prank(alice);
        book.cancel(a);
        vm.expectEmit(address(book));
        emit PledgeBook.CollectFailed(b, book.currentMonth());
        book.collect(_ids(a, b));
        assertEq(jpy.balanceOf(abroad), 0);
        vm.prank(bob);
        vm.expectRevert(PledgeBook.NotMember.selector);
        book.cancel(a);
    }

    function test_GiftIsSelfCallOnly() public {
        _pledge(alice, 1_000);
        vm.expectRevert(PledgeBook.NotMember.selector);
        book.gift(alice, stranger, 1_000);
    }
}
