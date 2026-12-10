
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract DocumentVerification {

    address public admin;

    struct Document {
        address issuer;
        uint256 timestamp;
        bool exists;
    }

    mapping(bytes32 => Document) public documents;

    event DocumentRegistered(
        bytes32 indexed documentHash,
        address indexed issuer,
        uint256 timestamp
    );

    constructor() {
        admin = msg.sender;
    }

    function registerDocument(bytes32 documentHash) public {
        require(msg.sender == admin, "Only admin can register");
        require(!documents[documentHash].exists, "Document already registered");

        documents[documentHash] = Document({
            issuer: msg.sender,
            timestamp: block.timestamp,
            exists: true
        });

        emit DocumentRegistered(
            documentHash,
            msg.sender,
            block.timestamp
        );
    }

    function verifyDocument(bytes32 documentHash)
        public
        view
        returns (bool, address, uint256)
    {
        Document memory doc = documents[documentHash];

        return (
            doc.exists,
            doc.issuer,
            doc.timestamp
        );
    }
}
