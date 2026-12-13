// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

/// @title Court
/// @notice The courts' contract (provisional implementation, ADR 0038). A judgment records the
///         case, the hash of the judgment text, and the one call that carries it out. It takes
///         effect when `threshold` current judges have approved it (a panel), and then anyone
///         executes it. Other contracts accept court actions only from this contract, so the
///         court's power reaches exactly the functions they open to it, and no administrator can
///         hand that power to someone else.
///         Judges are appointed and dismissed, and the threshold set, only by the Diet contract.
/// @dev Provisional: one court for the whole state; no instances or appeals.
contract Court {
    struct Judgment {
        bytes32 caseRef;
        bytes32 judgmentHash;
        address target;
        bytes data;
        address[] approvers;
        bool executed;
    }

    address public immutable diet;
    mapping(address account => bool) public isJudge;
    uint256 public judgeCount;
    uint256 public threshold;

    mapping(uint256 id => Judgment) private _judgments;
    mapping(uint256 id => mapping(address judge => bool)) public hasApproved;
    uint256 public judgmentCount;

    event JudgeAppointed(address indexed judge);
    event JudgeDismissed(address indexed judge);
    event ThresholdSet(uint256 threshold);
    event JudgmentProposed(uint256 indexed id, bytes32 indexed caseRef, bytes32 judgmentHash, address target);
    event JudgmentApproved(uint256 indexed id, address indexed judge);
    event JudgmentExecuted(uint256 indexed id);

    error NotDiet();
    error NotJudge();
    error AlreadyJudge();
    error BadThreshold();
    error AlreadyApproved();
    error InvalidState();
    error NotEnoughApprovals(uint256 approvals, uint256 threshold);
    error CallFailed(bytes reason);

    constructor(address diet_, address[] memory judges, uint256 threshold_) {
        diet = diet_;
        for (uint256 i; i < judges.length; ++i) {
            _appoint(judges[i]);
        }
        _setThreshold(threshold_);
    }

    modifier onlyDiet() {
        if (msg.sender != diet) revert NotDiet();
        _;
    }

    modifier onlyJudge() {
        if (!isJudge[msg.sender]) revert NotJudge();
        _;
    }

    // ---------------- appointments (Diet only) ----------------

    function appointJudge(address judge) external onlyDiet {
        _appoint(judge);
    }

    function dismissJudge(address judge) external onlyDiet {
        if (!isJudge[judge]) revert NotJudge();
        if (judgeCount - 1 < threshold) revert BadThreshold();
        isJudge[judge] = false;
        judgeCount -= 1;
        emit JudgeDismissed(judge);
    }

    function setThreshold(uint256 threshold_) external onlyDiet {
        _setThreshold(threshold_);
    }

    // ---------------- judgments ----------------

    /// @notice A judge proposes a judgment; the proposer's approval is counted.
    function propose(bytes32 caseRef, bytes32 judgmentHash, address target, bytes calldata data)
        external
        onlyJudge
        returns (uint256 id)
    {
        id = ++judgmentCount;
        Judgment storage j = _judgments[id];
        j.caseRef = caseRef;
        j.judgmentHash = judgmentHash;
        j.target = target;
        j.data = data;
        emit JudgmentProposed(id, caseRef, judgmentHash, target);
        _approve(id);
    }

    function approve(uint256 id) external onlyJudge {
        if (_judgments[id].target == address(0)) revert InvalidState();
        _approve(id);
    }

    /// @notice Anyone executes a judgment approved by `threshold` judges still in office.
    function execute(uint256 id) external {
        Judgment storage j = _judgments[id];
        if (j.target == address(0) || j.executed) revert InvalidState();
        uint256 approvals = currentApprovals(id);
        if (approvals < threshold) revert NotEnoughApprovals(approvals, threshold);
        j.executed = true;
        (bool ok, bytes memory reason) = j.target.call(j.data);
        if (!ok) revert CallFailed(reason);
        emit JudgmentExecuted(id);
    }

    /// @notice Approvals from judges currently in office (dismissed judges no longer count).
    function currentApprovals(uint256 id) public view returns (uint256 count) {
        address[] storage a = _judgments[id].approvers;
        for (uint256 i; i < a.length; ++i) {
            if (isJudge[a[i]]) ++count;
        }
    }

    function getJudgment(uint256 id) external view returns (Judgment memory) {
        return _judgments[id];
    }

    // ---------------- internal ----------------

    function _appoint(address judge) private {
        if (isJudge[judge]) revert AlreadyJudge();
        isJudge[judge] = true;
        judgeCount += 1;
        emit JudgeAppointed(judge);
    }

    function _setThreshold(uint256 threshold_) private {
        if (threshold_ == 0 || threshold_ > judgeCount) revert BadThreshold();
        threshold = threshold_;
        emit ThresholdSet(threshold_);
    }

    function _approve(uint256 id) private {
        Judgment storage j = _judgments[id];
        if (j.executed) revert InvalidState();
        if (hasApproved[id][msg.sender]) revert AlreadyApproved();
        hasApproved[id][msg.sender] = true;
        j.approvers.push(msg.sender);
        emit JudgmentApproved(id, msg.sender);
    }
}
