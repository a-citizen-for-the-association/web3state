// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {Test} from "forge-std/Test.sol";
import {Diet} from "../../src/governance/Diet.sol";
import {Court} from "../../src/governance/Court.sol";

/// @notice Deploys a Diet (3 members, majority, 7-day timelock) and a Court (3 judges appointed
///         by the Diet, panel of 2), and helpers that carry out a judgment or a law (ADR 0038).
abstract contract Institutions is Test {
    uint64 constant DIET_TIMELOCK = 7 days;

    address member1 = makeAddr("member1");
    address member2 = makeAddr("member2");
    address member3 = makeAddr("member3");
    address judge1 = makeAddr("judge1");
    address judge2 = makeAddr("judge2");
    address judge3 = makeAddr("judge3");

    Diet diet;
    Court court;

    function _deployInstitutions() internal {
        address[] memory members = new address[](3);
        members[0] = member1;
        members[1] = member2;
        members[2] = member3;
        diet = new Diet(members, DIET_TIMELOCK);
        address[] memory judges = new address[](3);
        judges[0] = judge1;
        judges[1] = judge2;
        judges[2] = judge3;
        court = new Court(address(diet), judges, 2);
    }

    /// @notice Two judges approve a judgment carrying out `data` on `target`; then it executes.
    function _judge(address target, bytes memory data) internal returns (uint256 id) {
        vm.prank(judge1);
        id = court.propose(keccak256("case"), keccak256(data), target, data);
        vm.prank(judge2);
        court.approve(id);
        court.execute(id);
    }

    /// @notice Two of three members pass a bill; it executes after the timelock.
    function _law(address target, bytes memory data) internal returns (uint256 id) {
        vm.prank(member1);
        id = diet.propose(keccak256(data), target, data);
        vm.prank(member2);
        diet.vote(id);
        vm.warp(block.timestamp + DIET_TIMELOCK);
        diet.execute(id);
    }
}
