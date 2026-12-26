// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {IOfficialContractRegistry} from "../interfaces/IOfficialContractRegistry.sol";
import {Kinds} from "../core/Kinds.sol";

/// @title PledgeBook
/// @notice Standing monthly gifts from residents (provisional implementation, story 06). A
///         resident pledges a fixed amount a month to one recipient; anyone may then collect it
///         once per calendar month (JST) by `transferFrom` from the resident's own address. The
///         sender of every gift is the resident, so the digital yen's rules apply to each person
///         as if they had sent it themselves (for example the cap on sending to unregistered
///         addresses, ADR 0031). Pooling first and paying out from one address would make one
///         sender of many people's gifts.
/// @dev The resident approves this contract for the digital yen. Cancelling stops future
///      collections at once. A failed gift (balance, allowance, cap, suspension) is recorded and
///      does not stop the others in the batch.
contract PledgeBook {
    struct Pledge {
        address member;
        address to;
        uint128 monthly;
        uint32 lastMonth; // months since year 0 (JST), 0 = never collected
        bool active;
    }

    IERC20 public immutable jpy;
    IOfficialContractRegistry public immutable registry;

    Pledge[] private _pledges;
    mapping(address member => mapping(address to => uint256 idPlusOne)) public pledgeOf;

    event Pledged(uint256 indexed id, address indexed member, address indexed to, uint256 monthly);
    event Cancelled(uint256 indexed id);
    event Collected(uint256 indexed id, address indexed member, address indexed to, uint256 amount, uint32 month);
    event CollectFailed(uint256 indexed id, uint32 month);

    error NotResident();
    error AlreadyPledged();
    error ZeroAmount();
    error NotMember();

    constructor(IERC20 jpy_, IOfficialContractRegistry registry_) {
        jpy = jpy_;
        registry = registry_;
    }

    /// @notice One pledge per resident and recipient.
    function pledge(address to, uint128 monthly) external returns (uint256 id) {
        if (!registry.isRegisteredAs(msg.sender, Kinds.RESIDENT)) revert NotResident();
        if (monthly == 0) revert ZeroAmount();
        if (pledgeOf[msg.sender][to] != 0) revert AlreadyPledged();
        id = _pledges.length;
        _pledges.push(Pledge(msg.sender, to, monthly, 0, true));
        pledgeOf[msg.sender][to] = id + 1;
        emit Pledged(id, msg.sender, to, monthly);
    }

    function cancel(uint256 id) external {
        Pledge storage p = _pledges[id];
        if (p.member != msg.sender) revert NotMember();
        p.active = false;
        delete pledgeOf[msg.sender][p.to];
        emit Cancelled(id);
    }

    /// @notice Collects this month's gift for each listed pledge not yet collected this month.
    function collect(uint256[] calldata ids) external {
        uint32 month = currentMonth();
        for (uint256 i; i < ids.length; ++i) {
            Pledge storage p = _pledges[ids[i]];
            if (!p.active || p.lastMonth >= month) continue;
            try this.gift(p.member, p.to, p.monthly) {
                p.lastMonth = month;
                emit Collected(ids[i], p.member, p.to, p.monthly, month);
            } catch {
                emit CollectFailed(ids[i], month);
            }
        }
    }

    /// @dev External so that `collect` can isolate failures; self-call only.
    function gift(address from, address to, uint256 amount) external {
        if (msg.sender != address(this)) revert NotMember();
        bool ok = jpy.transferFrom(from, to, amount);
        require(ok);
    }

    function getPledge(uint256 id) external view returns (Pledge memory) {
        return _pledges[id];
    }

    function pledgeCount() external view returns (uint256) {
        return _pledges.length;
    }

    /// @notice Calendar month in Japan Standard Time, as year * 12 + month.
    function currentMonth() public view returns (uint32) {
        uint256 z = (block.timestamp + 9 hours) / 1 days + 719_468; // days-to-civil (H. Hinnant)
        uint256 era = z / 146_097;
        uint256 doe = z - era * 146_097;
        uint256 yoe = (doe - doe / 1460 + doe / 36_524 - doe / 146_096) / 365;
        uint256 y = yoe + era * 400;
        uint256 doy = doe - (365 * yoe + yoe / 4 - yoe / 100);
        uint256 mp = (5 * doy + 2) / 153;
        uint256 m = mp < 10 ? mp + 3 : mp - 9;
        if (m <= 2) y += 1;
        return uint32(y * 12 + m);
    }
}
