
import json
import os
from pathlib import Path

from web3 import Web3
from dotenv import load_dotenv

load_dotenv()

# Connect to local Ethereum blockchain
BLOCKCHAIN_URL = os.getenv(
    "BLOCKCHAIN_URL",
    "http://127.0.0.1:8545"
)

w3 = Web3(Web3.HTTPProvider(BLOCKCHAIN_URL))

if not w3.is_connected():
    raise ConnectionError(
        "Cannot connect to blockchain. Start Hardhat node first."
    )

# Load contract address and ABI
PROJECT_ROOT = Path(__file__).resolve().parent.parent

contract_path = PROJECT_ROOT / "blockchain" / "contract.json"

with open(contract_path, "r") as file:
    contract_data = json.load(file)

contract_address = Web3.to_checksum_address(
    contract_data["address"]
)

contract = w3.eth.contract(
    address=contract_address,
    abi=contract_data["abi"]
)

# First Hardhat account (local development only)
account = w3.eth.accounts[0]


def register_document(hash_hex):
    document_hash = bytes.fromhex(hash_hex)

    transaction = contract.functions.registerDocument(
        document_hash
    ).transact({"from": account})

    receipt = w3.eth.wait_for_transaction_receipt(transaction)

    return receipt.transactionHash.hex()


def verify_document(hash_hex):
    document_hash = bytes.fromhex(hash_hex)

    exists, issuer, timestamp = (
        contract.functions.verifyDocument(document_hash).call()
    )

    return {
        "exists": exists,
        "issuer": issuer,
        "timestamp": timestamp
    }
