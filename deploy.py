from solcx import compile_source, install_solc, set_solc_version
from web3 import Web3
import json

install_solc('0.8.0')
set_solc_version('0.8.0')

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

print("Connected:", w3.is_connected())

with open("contract.sol", "r") as file:
    contract_source = file.read()

compiled_sol = compile_source(contract_source)
contract_id, contract_interface = compiled_sol.popitem()

abi = contract_interface['abi']
bytecode = contract_interface['bin']

account = w3.eth.accounts[0]

BlockTrace = w3.eth.contract(abi=abi, bytecode=bytecode)

tx_hash = BlockTrace.constructor().transact({'from': account})
tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("Contract deployed at:", tx_receipt.contractAddress)

# ✅ SAVE ABI CORRECTLY
with open("abi.json", "w") as f:
    json.dump(abi, f)
