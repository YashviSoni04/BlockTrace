
import streamlit as st
from web3 import Web3
import json
import uuid
import qrcode
from io import BytesIO
from PIL import Image
import numpy as np
from pyzbar.pyzbar import decode

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

with open("abi.json") as f:
    abi = json.load(f)

contract_address = "0x7874FE4aA8D23b1419DEbBD0F6515CB92d004d89".strip()

contract = w3.eth.contract(address=contract_address, abi=abi)

account = w3.eth.accounts[0]


st.header("Add Product")

name = st.text_input("Product Name")
batch = st.text_input("Batch ID")
manufacturer = st.text_input("Manufacturer")
location = st.text_input("Location")

if st.button("Add Product"):
    product_id = str(uuid.uuid4())

    contract.functions.addProduct(
        product_id, name, batch, manufacturer, location
    ).transact({'from': account})

    st.success("Product Added")

    # ✅ QR GENERATION
    qr = qrcode.make(product_id)
    buf = BytesIO()
    qr.save(buf)

    st.image(buf.getvalue(), caption="QR Code")

    st.download_button(
        "Download QR",
        buf.getvalue(),
        file_name="product_qr.png"
    )


st.header("View Products")

count = contract.functions.getProductsCount().call()

for i in range(count):
    p = contract.functions.getProduct(i).call()

    st.write("Name:", p[1])
    st.write("Batch:", p[2])
    st.write("Manufacturer:", p[3])
    st.write("Location:", p[4])

    qr = qrcode.make(p[0])
    buf = BytesIO()
    qr.save(buf)

    st.image(buf.getvalue())

st.header("Verify Product")

if "qr_data" not in st.session_state:
    st.session_state.qr_data = None

tab1, tab2 = st.tabs(["Camera", "Upload"])

# Camera
with tab1:
    img = st.camera_input("Scan QR")

    if img:
        image = Image.open(img)
        decoded = decode(np.array(image))

        if decoded:
            st.session_state.qr_data = decoded[0].data.decode("utf-8")

# Upload
with tab2:
    file = st.file_uploader("Upload QR")

    if file:
        image = Image.open(file)
        decoded = decode(np.array(image))

        if decoded:
            st.session_state.qr_data = decoded[0].data.decode("utf-8")

# ✅ ALWAYS VISIBLE BUTTON
if st.button("Verify Product"):

    if not st.session_state.qr_data:
        st.warning("Scan or upload QR first")

    else:
        count = contract.functions.getProductsCount().call()
        found = False

        for i in range(count):
            p = contract.functions.getProduct(i).call()

            if p[0] == st.session_state.qr_data:
                found = True
                st.success("Genuine Product")
                st.write(p)
                break

        if not found:
            st.error("Fake Product")
