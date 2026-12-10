
import streamlit as st
from datetime import datetime

from backend.hashing import generate_hash
from backend.blockchain import register_document, verify_document

# Page configuration
st.set_page_config(
    page_title="Document Integrity Verification",
    page_icon="🔐",
    layout="centered"
)

# Application title
st.title("🔐 Document Integrity Verification System")

st.write(
    "A blockchain-based application to register "
    "and verify document authenticity."
)

st.divider()

# Upload PDF
st.subheader("📄 Upload Your Document")

uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    file_bytes = uploaded_file.getvalue()

    # Generate SHA-256 hash
    file_hash = generate_hash(file_bytes)

    st.success("Document uploaded successfully!")

    st.write("**File Name:**", uploaded_file.name)

    st.write("**SHA-256 Hash:**")
    st.code(file_hash)

    st.divider()

    # Register document
    st.subheader("1. Register Document")

    if st.button("Register on Blockchain"):

        try:
            tx_hash = register_document(file_hash)

            st.success("Document registered successfully!")

            st.write("**Transaction Hash:**")
            st.code(tx_hash)

        except Exception as e:
            st.error(f"Registration failed: {str(e)}")

    st.divider()

    # Verify document
    st.subheader("2. Verify Document")

    if st.button("Verify Document"):

        try:
            result = verify_document(file_hash)

            if result["exists"]:

                st.success("Document is authentic!")

                st.write("**Issuer Address:**")
                st.code(result["issuer"])

                registration_time = datetime.fromtimestamp(
                    result["timestamp"]
                )

                st.write(
                    "**Registration Time:**",
                    registration_time.strftime("%d-%m-%Y %H:%M:%S")
                )

            else:
                st.error(
                    "Document not found on blockchain. "
                    "It may be modified or unregistered."
                )

        except Exception as e:
            st.error(f"Verification failed: {str(e)}")

else:
    st.info("Please upload a PDF document to get started.")

st.divider()

st.caption(
    "Powered by Python | Streamlit | Ethereum | Solidity | SHA-256"
)
