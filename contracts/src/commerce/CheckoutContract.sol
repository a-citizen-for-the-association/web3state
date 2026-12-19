// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import {IOfficialContractRegistry} from "../interfaces/IOfficialContractRegistry.sol";
import {Kinds} from "../core/Kinds.sol";

/// @title CheckoutContract
/// @notice A shop's till (provisional implementation). The shop opens a bill; the customer pays it;
///         the digital yen moves directly from the customer to the shop. Whether item codes are
///         recorded is a setting fixed when the contract is created (`recordsItems`). When it is
///         on, the bill lists each item (JAN code, quantity, unit price), the shop states it, and
///         paying the bill is the customer's consent to the record.
/// @dev Story 02 (user, 2026-12-20). Item records carry no name: only the paying address, as every
///      transaction does (ADR 0039). Bills are open to any payer: at the till the shop does not yet
///      know the customer's address. The customer approves this contract once to draw payments.
contract CheckoutContract {
    using SafeERC20 for IERC20;

    struct Item {
        uint64 jan; // 13-digit JAN (GS1) code; the leading digits identify the maker
        uint32 quantity;
        uint128 unitPrice; // yen
    }

    struct Bill {
        uint256 amount;
        bool paid;
    }

    IERC20 public immutable jpy;
    address public immutable shop;
    bool public immutable recordsItems;
    mapping(uint256 id => Bill) public bills;
    uint256 public billCount;

    /// @dev `items` is empty when the contract does not record items.
    event BillOpened(uint256 indexed id, uint256 amount, Item[] items);
    event BillPaid(uint256 indexed id, address indexed customer, uint256 amount);

    error NotShop();
    error ZeroAmount();
    error ItemsNotRecorded();
    error ItemsRequired();
    error ItemsDoNotAddUp();
    error InvalidState();

    constructor(IERC20 jpy_, address shop_, bool recordsItems_) {
        jpy = jpy_;
        shop = shop_;
        recordsItems = recordsItems_;
    }

    function openBill(uint256 amount, Item[] calldata items) external returns (uint256 id) {
        if (msg.sender != shop) revert NotShop();
        if (amount == 0) revert ZeroAmount();
        if (recordsItems) {
            if (items.length == 0) revert ItemsRequired();
            uint256 sum;
            for (uint256 i; i < items.length; ++i) {
                sum += uint256(items[i].quantity) * items[i].unitPrice;
            }
            if (sum != amount) revert ItemsDoNotAddUp();
        } else if (items.length != 0) {
            revert ItemsNotRecorded();
        }
        id = ++billCount;
        bills[id].amount = amount;
        emit BillOpened(id, amount, items);
    }

    function pay(uint256 id) external {
        Bill storage b = bills[id];
        if (b.amount == 0 || b.paid) revert InvalidState();
        b.paid = true;
        jpy.safeTransferFrom(msg.sender, shop, b.amount);
        emit BillPaid(id, msg.sender, b.amount);
    }
}

/// @title CheckoutContractFactory
/// @notice Deploys one CheckoutContract per registered corporation, with the shop's chosen item
///         setting, and registers it, so anyone can tell which tills a shop uses from public data.
contract CheckoutContractFactory {
    IOfficialContractRegistry public immutable registry;
    IERC20 public immutable jpy;
    mapping(address shop => address checkout) public checkoutOf;

    event CheckoutCreated(address indexed shop, address indexed checkout, bool recordsItems);

    error NotCorporation();
    error AlreadyCreated();

    constructor(IOfficialContractRegistry registry_, IERC20 jpy_) {
        registry = registry_;
        jpy = jpy_;
    }

    function create(bool recordsItems) external returns (CheckoutContract c) {
        if (!registry.isRegisteredAs(msg.sender, Kinds.CORPORATION)) revert NotCorporation();
        if (checkoutOf[msg.sender] != address(0)) revert AlreadyCreated();
        c = new CheckoutContract(jpy, msg.sender, recordsItems);
        checkoutOf[msg.sender] = address(c);
        registry.register(address(c));
        emit CheckoutCreated(msg.sender, address(c), recordsItems);
    }
}
