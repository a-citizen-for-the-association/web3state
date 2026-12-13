// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {IOfficialContractRegistry} from "../interfaces/IOfficialContractRegistry.sol";

/// @title RegisteredJPY
/// @notice Reference digital yen for tests: the Bank of Japan's retail CBDC, distributed in two
///         tiers, carrying the transfer rule set by law (ADR 0033; provisional implementation).
///         The issuer is the Bank of Japan, which issues and redeems only to and from banks.
///
///         No admin and no roles (ADR 0037, the closed list of money rules): the issuer and the
///         successor-migration contract are fixed at deployment and can never be changed or
///         added to. The issuer burns only its own holding (a bank redeems by sending digital yen
///         to the issuer first); nobody can burn anyone else's balance.
///
///         Rule (ADR 0031):
///         - registered -> unregistered: within a cumulative cap per sender per period;
///         - VIP sender: cap zero;
///         - exempt sender (bank, licensed exchanger): no cap (the "recipient's own currency
///           only" rule is enforced off-chain by records and licence law);
///         - suspended sender: nothing leaves except through the successor-migration contract;
///         - everything else is free and checked afterwards.
/// @dev Spec: docs/state-design/certified-stablecoin/README.md ("Transfer rule").
contract RegisteredJPY is ERC20 {
    /// @notice The Bank of Japan (in production, its multisig contract, so that keys can be
    ///         rotated inside it without any power here).
    address public immutable issuer;
    /// @notice The successor-migration contract, the only address that may move funds out of
    ///         another address, and only on an executed light or heavy path under its own rules.
    ///         Zero means migration is disabled.
    address public immutable migrator;

    IOfficialContractRegistry public immutable registry;

    /// @notice Amount each sender has sent to unregistered addresses, per period index.
    mapping(address sender => mapping(uint256 period => uint256)) public sentToUnregistered;

    bool private _migrating;

    error NotIssuer();
    error NotMigrator();
    error SenderSuspended();
    error VipCannotSendToUnregistered();
    error UnregisteredCapExceeded(uint256 alreadySent, uint256 amount, uint256 cap);

    constructor(address issuer_, address migrator_, IOfficialContractRegistry registry_)
        ERC20("Registered JPY (test)", "rJPY")
    {
        issuer = issuer_;
        migrator = migrator_;
        registry = registry_;
    }

    function decimals() public pure override returns (uint8) {
        return 0; // 1 token = 1 yen
    }

    function mint(address to, uint256 amount) external {
        if (msg.sender != issuer) revert NotIssuer();
        _mint(to, amount);
    }

    /// @notice Burns from the issuer's own holding only (redemption after a bank has sent the
    ///         amount to the issuer).
    function burn(uint256 amount) external {
        if (msg.sender != issuer) revert NotIssuer();
        _burn(issuer, amount);
    }

    /// @notice Moves funds for an executed successor migration (bypasses the sender checks,
    ///         which is the only way out of a suspended address).
    function migrate(address from, address to, uint256 amount) external {
        if (msg.sender != migrator || migrator == address(0)) revert NotMigrator();
        _migrating = true;
        _transfer(from, to, amount);
        _migrating = false;
    }

    function currentPeriod() public view returns (uint256) {
        return block.timestamp / registry.capPeriod();
    }

    function remainingUnregisteredAllowance(address sender) external view returns (uint256) {
        if (registry.isVip(sender)) return 0;
        uint256 cap = registry.unregisteredCap();
        uint256 sent = sentToUnregistered[sender][currentPeriod()];
        return sent >= cap ? 0 : cap - sent;
    }

    function _update(address from, address to, uint256 value) internal override {
        // Mint, burn and migrations are not ordinary transfers.
        if (from != address(0) && to != address(0) && !_migrating) {
            _checkTransfer(from, to, value);
        }
        super._update(from, to, value);
    }

    function _checkTransfer(address from, address to, uint256 value) private {
        if (registry.isSuspended(from)) revert SenderSuspended();
        if (!registry.isRegistered(from) || registry.isRegistered(to)) return; // free
        if (registry.isExempt(from)) return;
        if (registry.isVip(from)) revert VipCannotSendToUnregistered();

        uint256 period = currentPeriod();
        uint256 sent = sentToUnregistered[from][period];
        uint256 cap = registry.unregisteredCap();
        if (sent + value > cap) revert UnregisteredCapExceeded(sent, value, cap);
        sentToUnregistered[from][period] = sent + value;
    }
}
