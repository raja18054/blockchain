import streamlit as st
import hashlib
import datetime

# ---------- PAGE SETUP ----------
st.set_page_config(page_title="Blockchain", layout="wide")

# ---------- CUSTOM CSS ----------
st.markdown("""
    <style>
    body {
        background: linear-gradient(120deg, #E0EAFC, #CFDEF3);
        color: #1e1e2f;
        font-family: 'Segoe UI', sans-serif;
    }
    .main {
        background-color: transparent !important;
    }
    h1 {
        color: #4A00E0;
        text-align: center;
        font-weight: 800;
        letter-spacing: 1px;
    }
    .block-card {
        background: rgba(255, 255, 255, 0.85);
        border-radius: 15px;
        padding: 20px 25px;
        margin-bottom: 20px;
        box-shadow: 0px 8px 20px rgba(0,0,0,0.15);
        border: 1px solid rgba(255,255,255,0.4);
    }
    .block-header {
        font-size: 22px;
        font-weight: bold;
        color: #4A00E0;
    }
    .stButton>button {
        background: linear-gradient(90deg, #6a11cb, #2575fc);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        font-size: 15px;
        transition: all 0.2s ease-in-out;
    }
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 10px rgba(0,0,0,0.2);
    }
    .css-1d391kg p {
        color: #333333;
    }
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #6a11cb, #2575fc);
        color: white;
    }
    .sidebar .sidebar-content h2 {
        color: white !important;
    }
    code {
        background: rgba(74,0,224,0.1);
        color: #4A00E0;
        padding: 2px 6px;
        border-radius: 6px;
        font-size: 13px;
    }
    </style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("<h1>⚡ Blockchain Ledger</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#555;'>A simple blockchain ledger with modern UI</p>", unsafe_allow_html=True)
st.write("---")

# ---------- INITIALIZE SESSION ----------
if "previous_hash" not in st.session_state:
    st.session_state.previous_hash = "0000"
if "block_number" not in st.session_state:
    st.session_state.block_number = 0
if "ledger" not in st.session_state:
    st.session_state.ledger = []

# ---------- SIDEBAR ----------
st.sidebar.title("➕ Add Transaction")
sender = st.sidebar.text_input("👤 Sender Name")
receiver = st.sidebar.text_input("💸 Receiver Name")
amount = st.sidebar.text_input("💰 Amount (₹)")

def generate_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()

if st.sidebar.button("Add Block"):
    if not sender or not receiver or not amount:
        st.sidebar.error("⚠️ Please fill all fields!")
    else:
        st.session_state.block_number += 1
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        data = f"Block:{st.session_state.block_number}|{sender}{receiver}{amount}{st.session_state.previous_hash}{timestamp}"
        block_hash = generate_hash(data)

        block = {
            "Block #": st.session_state.block_number,
            "Sender": sender,
            "Receiver": receiver,
            "Amount": amount,
            "Timestamp": timestamp,
            "Prev Hash": st.session_state.previous_hash,
            "Hash": block_hash
        }

        st.session_state.ledger.append(block)
        st.session_state.previous_hash = block_hash
        st.sidebar.success("✅ Block Added Successfully!")

# ---------- DISPLAY LEDGER ----------
st.subheader("📜 Blockchain Ledger")
if len(st.session_state.ledger) == 0:
    st.info("No blocks yet. Add one from the sidebar!")
else:
    for block in reversed(st.session_state.ledger):
        st.markdown(f"""
        <div class="block-card">
            <div class="block-header">Block #{block['Block #']}</div>
            <p><b>👤 Sender:</b> {block['Sender']}</p>
            <p><b>💸 Receiver:</b> {block['Receiver']}</p>
            <p><b>💰 Amount:</b> ₹{block['Amount']}</p>
            <p><b>🕒 Timestamp:</b> {block['Timestamp']}</p>
            <p><b>🔗 Prev Hash:</b> <code>{block['Prev Hash']}</code></p>
            <p><b>🔒 Hash:</b> <code>{block['Hash']}</code></p>
        </div>
        """, unsafe_allow_html=True)

# ---------- CLEAR BUTTON ----------
if st.sidebar.button("🧹 Clear Blockchain"):
    st.session_state.ledger = []
    st.session_state.previous_hash = "0000"
    st.session_state.block_number = 0
    st.sidebar.warning("🗑️ Ledger Cleared!")
