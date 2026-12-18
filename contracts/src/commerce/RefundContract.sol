// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {IOfficialContractRegistry} from "../interfaces/IOfficialContractRegistry.sol";
import {Kinds} from "../core/Kinds.sol";

/// @title RefundContract
/// @notice A shop's refund desk (provisional implementation). The customer requests a refund,
///         citing the purchase transaction; the shop accepts or rejects it; an accepted refund is
///         paid from this contract's address. Because refunds come from a contract that the
///         refund factory registered, anyone (the tax office included) can tell a refund from
///         income using public data alone, without a statement from the customer.
/// @dev Story 01 (user, 2026-12-19). The purchase hash is not checked on-chain; analysis tools
///      match it to the original payment afterwards. The shop funds each refund at acceptance
///      through an allowance. Disputes and partial-delivery rules are left to later designs.
contract RefundContract {
    using SafeERC20 for IERC20;

    enum Status {
        None,
        Requested,
        Refunded,
        Rejected
    }

    struct Request {
        address customer;
        bytes32 purchaseTx;
        uint256 amount;
        Status status;
    }

    IERC20 public immutable jpy;
    address public immutable shop;
    mapping(uint256 id => Request) public requests;
    uint256 public requestCount;

    event RefundRequested(uint256 indexed id, address indexed customer, bytes32 indexed purchaseTx, uint256 amount);
    event Refunded(uint256 indexed id, address indexed customer, bytes32 indexed purchaseTx, uint256 amount);
    event RefundRejected(uint256 indexed id, bytes32 reasonHash);

    error NotShop();
    error InvalidState();
    error ZeroAmount();

    constructor(IERC20 jpy_, address shop_) {
        jpy = jpy_;
        shop = shop_;
    }

    modifier onlyShop() {
        if (msg.sender != shop) revert NotShop();
        _;
    }

    function request(bytes32 purchaseTx, uint256 amount) external returns (uint256 id) {
        if (amount == 0) revert ZeroAmount();
        id = ++requestCount;
        requests[id] = Request(msg.sender, purchaseTx, amount, Status.Requested);
        emit RefundRequested(id, msg.sender, purchaseTx, amount);
    }

    /// @notice The shop accepts: the amount moves from the shop to this contract and on to the
    ///         customer, so the customer's receipt comes from the refund contract.
    function accept(uint256 id) external onlyShop {
        Request storage r = requests[id];
        if (r.status != Status.Requested) revert InvalidState();
        r.status = Status.Refunded;
        jpy.safeTransferFrom(shop, address(this), r.amount);
        jpy.safeTransfer(r.customer, r.amount);
        emit Refunded(id, r.customer, r.purchaseTx, r.amount);
    }

    function reject(uint256 id, bytes32 reasonHash) external onlyShop {
        Request storage r = requests[id];
        if (r.status != Status.Requested) revert InvalidState();
        r.status = Status.Rejected;
        emit RefundRejected(id, reasonHash);
    }
}

/// @title RefundContractFactory
/// @notice Deploys one RefundContract per registered corporation and registers it, so that its
///         payments are recognisable as refunds from public data (registered by this factory).
contract RefundContractFactory {
    IOfficialContractRegistry public immutable registry;
    IERC20 public immutable jpy;
    mapping(address shop => address refundContract) public refundContractOf;

    event RefundContractCreated(address indexed shop, address indexed refundContract);

    error NotCorporation();
    error AlreadyCreated();

    constructor(IOfficialContractRegistry registry_, IERC20 jpy_) {
        registry = registry_;
        jpy = jpy_;
    }

    function create() external returns (RefundContract rc) {
        if (!registry.isRegisteredAs(msg.sender, Kinds.CORPORATION)) revert NotCorporation();
        if (refundContractOf[msg.sender] != address(0)) revert AlreadyCreated();
        rc = new RefundContract(jpy, msg.sender);
        refundContractOf[msg.sender] = address(rc);
        registry.register(address(rc));
        emit RefundContractCreated(msg.sender, address(rc));
    }
}
