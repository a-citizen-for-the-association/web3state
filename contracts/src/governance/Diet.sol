// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

/// @title Diet
/// @notice The national legislature's contract (provisional implementation, ADR 0038). A bill
///         names one call (target + calldata) and the hash of its text. It passes when a majority
///         of the current members have voted for it, and can be executed by anyone only after a
///         public timelock. The Diet is the only party that appoints and dismisses judges and
///         changes the legal parameters of the registry.
/// @dev Provisional: members are fixed at deployment. In the final design members are seated
///      from election results (Election contract), so that no single party seats them; that link
///      is a backlog item. One chamber only.
contract Diet {
    struct Bill {
        bytes32 textHash;
        address target;
        bytes data;
        address[] voters;
        uint64 passedAt;
        bool executed;
    }

    /// @notice Seconds between passing and the earliest execution.
    uint64 public immutable timelock;
    mapping(address account => bool) public isMember;
    uint256 public memberCount;

    mapping(uint256 id => Bill) private _bills;
    mapping(uint256 id => mapping(address member => bool)) public hasVoted;
    uint256 public billCount;

    event BillProposed(uint256 indexed id, address indexed proposer, bytes32 textHash, address target);
    event Voted(uint256 indexed id, address indexed member);
    event BillPassed(uint256 indexed id, uint64 executableAt);
    event BillExecuted(uint256 indexed id);

    error NotMember();
    error NoMembers();
    error DuplicateMember();
    error AlreadyVoted();
    error InvalidState();
    error TimelockNotOver();
    error CallFailed(bytes reason);

    constructor(address[] memory members, uint64 timelock_) {
        if (members.length == 0) revert NoMembers();
        for (uint256 i; i < members.length; ++i) {
            if (isMember[members[i]]) revert DuplicateMember();
            isMember[members[i]] = true;
        }
        memberCount = members.length;
        timelock = timelock_;
    }

    modifier onlyMember() {
        if (!isMember[msg.sender]) revert NotMember();
        _;
    }

    /// @notice Proposes a bill; the proposer's vote is counted.
    function propose(bytes32 textHash, address target, bytes calldata data) external onlyMember returns (uint256 id) {
        id = ++billCount;
        Bill storage b = _bills[id];
        b.textHash = textHash;
        b.target = target;
        b.data = data;
        emit BillProposed(id, msg.sender, textHash, target);
        _vote(id);
    }

    function vote(uint256 id) external onlyMember {
        if (_bills[id].target == address(0)) revert InvalidState();
        _vote(id);
    }

    /// @notice Anyone executes a passed bill once the timelock is over.
    function execute(uint256 id) external {
        Bill storage b = _bills[id];
        if (b.passedAt == 0 || b.executed) revert InvalidState();
        if (block.timestamp < uint256(b.passedAt) + timelock) revert TimelockNotOver();
        b.executed = true;
        (bool ok, bytes memory reason) = b.target.call(b.data);
        if (!ok) revert CallFailed(reason);
        emit BillExecuted(id);
    }

    function getBill(uint256 id) external view returns (Bill memory) {
        return _bills[id];
    }

    function _vote(uint256 id) private {
        Bill storage b = _bills[id];
        if (b.passedAt != 0 || b.executed) revert InvalidState();
        if (hasVoted[id][msg.sender]) revert AlreadyVoted();
        hasVoted[id][msg.sender] = true;
        b.voters.push(msg.sender);
        emit Voted(id, msg.sender);
        if (b.voters.length * 2 > memberCount) {
            b.passedAt = uint64(block.timestamp);
            emit BillPassed(id, uint64(block.timestamp) + timelock);
        }
    }
}
