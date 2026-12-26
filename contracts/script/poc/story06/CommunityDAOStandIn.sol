// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";

/// @title CommunityDAOStandIn
/// @notice PoC only (story 06): a stand-in for the community's own mechanism in a country that has
///         no web3state registries. It is NOT part of web3state's design. The user's next project,
///         "community network", is meant to replace it; how it tells real people apart is exactly
///         what this stand-in cannot do (coordinators add addresses they cannot verify).
contract CommunityDAOStandIn {
    struct Proposal {
        address payee;
        uint256 amount;
        bytes32 docHash;
        uint64 deadline;
        uint32 yes;
        uint32 no;
        bool executed;
    }

    IERC20 public immutable token;
    address public immutable coordinator;
    uint32 public immutable quorum;
    mapping(address => bool) public isMember;
    uint256 public memberCount;
    Proposal[] private _proposals;
    mapping(uint256 id => mapping(address => bool)) public voted;

    event MembersAdded(uint256 count);
    event Proposed(uint256 indexed id, address indexed payee, uint256 amount, bytes32 docHash, uint64 deadline);
    event Voted(uint256 indexed id, address indexed voter, bool support);
    event Executed(uint256 indexed id, address indexed payee, uint256 amount, bool passed);

    error NotCoordinator();
    error NotMember();
    error AlreadyVoted();
    error InvalidState();

    constructor(IERC20 token_, address coordinator_, uint32 quorum_) {
        token = token_;
        coordinator = coordinator_;
        quorum = quorum_;
    }

    function addMembers(address[] calldata accounts) external {
        if (msg.sender != coordinator) revert NotCoordinator();
        for (uint256 i; i < accounts.length; ++i) {
            if (!isMember[accounts[i]]) {
                isMember[accounts[i]] = true;
                ++memberCount;
            }
        }
        emit MembersAdded(accounts.length);
    }

    function propose(address payee, uint256 amount, bytes32 docHash, uint64 deadline) external returns (uint256 id) {
        if (!isMember[msg.sender]) revert NotMember();
        id = _proposals.length;
        _proposals.push(Proposal(payee, amount, docHash, deadline, 0, 0, false));
        emit Proposed(id, payee, amount, docHash, deadline);
    }

    function vote(uint256 id, bool support) external {
        if (!isMember[msg.sender]) revert NotMember();
        Proposal storage p = _proposals[id];
        if (block.timestamp > p.deadline) revert InvalidState();
        if (voted[id][msg.sender]) revert AlreadyVoted();
        voted[id][msg.sender] = true;
        if (support) ++p.yes;
        else ++p.no;
        emit Voted(id, msg.sender, support);
    }

    /// @notice After the deadline: pays if more yes than no and enough votes; closes either way.
    function execute(uint256 id) external {
        Proposal storage p = _proposals[id];
        if (block.timestamp <= p.deadline || p.executed) revert InvalidState();
        p.executed = true;
        bool passed = p.yes > p.no && p.yes + p.no >= quorum;
        if (passed) require(token.transfer(p.payee, p.amount));
        emit Executed(id, p.payee, p.amount, passed);
    }

    function getProposal(uint256 id) external view returns (Proposal memory) {
        return _proposals[id];
    }
}
