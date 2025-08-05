import streamlit as st
import requests
from streamlit_chat import message  # Optional: pip install streamlit-chat

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Assistant", layout="wide")
st.title("LLM Assistant")

# Sidebar menu
menu = st.sidebar.radio("📂 Navigation", ["💬 Chat", "🧠 Persona Memory", "📜 Conversation History"])

# Initialize session
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -------------------- 💬 Chat Page ---------------------
if menu == "💬 Chat":
    st.markdown("### Chat Interface")

    for i, turn in enumerate(st.session_state.chat_history):
        message(turn['user'], is_user=True, key=f"user_{i}")
        message(turn['assistant'], is_user=False, key=f"ai_{i}")

    user_input = st.chat_input("Ask me anything...")
    if user_input:
        with st.spinner("Thinking..."):
            response = requests.post(f"{API_URL}/chat", json={
                "message": user_input,
                "history": st.session_state.chat_history
            })

            if response.status_code == 200:
                data = response.json()
                st.session_state.chat_history = data["history"]
                st.rerun()
            else:
                st.error("❌ Error getting response from assistant")

# -------------------- 🧠 Persona Memory ---------------------
elif menu == "🧠 Persona Memory":
    st.markdown("### 🧠 Stored Persona Memory")

    res = requests.get(f"{API_URL}/persona")
    if res.status_code == 200:
        persona = res.json()

        sorted_persona = sorted(persona, key=lambda x: x["timestamp"], reverse=True)
        for mem in sorted_persona:
            with st.expander(f"📌 {mem['topic'].title()} — {mem['timestamp']}"):
                st.markdown(f"**Summary:** {mem['summary']}")
                st.markdown(f"**Source:** `{mem['source']}`")
    else:
        st.error("⚠️ Could not fetch persona memory.")

# -------------------- 📜 Conversation History ---------------------
elif menu == "📜 Conversation History":
    st.markdown("### 📜 Conversation History")

    try:
        convo_list = requests.get(f"{API_URL}/conversations").json()
        selected_date = st.selectbox("🗓️ Select a date", convo_list)

        if selected_date:
            convo = requests.get(f"{API_URL}/conversations/{selected_date}").json()
            for turn in convo:
                with st.chat_message("user"):
                    st.markdown(turn['user'])
                with st.chat_message("assistant"):
                    st.markdown(turn['assistant'])
    except Exception as e:
        st.error(f"⚠️ Failed to load conversations: {e}")

elif menu == "🔍 Semantic Search":
    st.markdown("### 🔍 Semantic Search in Persona Memory")

    query = st.text_input("Enter your search query:")
    if query:
        res = requests.get(f"{API_URL}/search", params={"query": query})
        if res.status_code == 200:
            results = res.json()
            for mem in results:
                with st.expander(f"📌 {mem['topic'].title()} — {mem['timestamp']}"):
                    st.markdown(f"**Summary:** {mem['summary']}")
                    st.markdown(f"**Source:** `{mem['source']}`")
        else:
            st.error("Failed to fetch search results.")

