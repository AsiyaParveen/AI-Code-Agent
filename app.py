import streamlit as st
from ai import get_ai_response
from utils import save_chat, load_chat, list_chats, delete_chat, delete_all_chats

st.set_page_config(page_title="AI Chat", layout="centered")

# CSS LOADER
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# SESSION INIT
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_title" not in st.session_state:
    st.session_state.chat_title = "New Chat"

if "loaded_title" not in st.session_state:
    st.session_state.loaded_title = None


# =========================
# SIDEBAR
# =========================
with st.sidebar:
    st.title("💬 Chats")

    # ➕ NEW CHAT
    if st.button("➕ New Chat"):
        st.session_state.messages = []
        st.session_state.chat_title = "New Chat"
        st.session_state.loaded_title = None
        st.rerun()

    st.divider()
    st.subheader("Previous Chats")

    # CHAT LIST
    for title in list_chats():
        col1, col2 = st.columns([0.8, 0.2])

        with col1:
            if st.button(title, key=f"chat_{title}"):
                st.session_state.chat_title = title
                st.session_state.messages = load_chat(title)
                st.session_state.loaded_title = title
                st.rerun()

        with col2:
            if st.button("🗑", key=f"del_{title}"):
                delete_chat(title)

                # reset if current chat deleted
                if st.session_state.chat_title == title:
                    st.session_state.messages = []
                    st.session_state.chat_title = "New Chat"
                    st.session_state.loaded_title = None

                st.rerun()

    st.divider()

    # 🧹 CLEAR ALL CHATS
    if st.button("🧹 Clear All Chats"):
        delete_all_chats()
        st.session_state.messages = []
        st.session_state.chat_title = "New Chat"
        st.session_state.loaded_title = None
        st.rerun()

    # AI MODE
    mode = st.selectbox(
        "AI Mode",
        ["Explain Code", "Debug Code", "Optimize Code"]
    )


# =========================
# MAIN UI
# =========================
st.title(st.session_state.chat_title)

# DISPLAY CHAT
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# INPUT BOX
prompt = st.chat_input("Paste code or ask something...")

# =========================
# AI RESPONSE LOGIC
# =========================
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    # AUTO TITLE FOR NEW CHAT
    if st.session_state.chat_title == "New Chat":
        st.session_state.chat_title = prompt[:30]

    response = get_ai_response(prompt, mode)

    st.session_state.messages.append({"role": "assistant", "content": response})

    # SAVE CHAT
    save_chat(st.session_state.chat_title, st.session_state.messages)

    st.rerun()