// SPDX-License-Identifier: MIT
pragma solidity ^0.8.38;

/// @title NoticeBoard
/// @notice A public board for notices addressed to addresses (provisional implementation).
///         Anyone may post; a wallet shows the notices addressed to it and filters them, for
///         example by whether the sender is a registered corporation. The notice body stays
///         off-chain; the chain keeps its hash and where to fetch it.
/// @dev Story 02 (2026-12-20): a maker invites its loyal customers' addresses to receive a sample.
///      Replies and delivery addresses are exchanged off-chain (ADR 0028). Spam control is left to
///      wallets' filters, in line with constraining minimally.
contract NoticeBoard {
    event Notice(address indexed from, address indexed to, bytes32 indexed contentHash, string uri);

    error NoRecipients();

    function post(address[] calldata to, bytes32 contentHash, string calldata uri) external {
        if (to.length == 0) revert NoRecipients();
        for (uint256 i; i < to.length; ++i) {
            emit Notice(msg.sender, to[i], contentHash, uri);
        }
    }
}
