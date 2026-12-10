from backend.blockchain import w3, contract, account

print("Blockchain connected:", w3.is_connected())
print("Chain ID:", w3.eth.chain_id)
print("Account:", account)
print("Contract address:", contract.address)

print("Python integration successful!")