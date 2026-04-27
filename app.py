import streamlit as st
import subprocess

st.set_page_config(page_title="PDF Chatbot", page_icon="📄", layout="centered")

# Header
st.title("📄 PDF Question Answering Chatbot")
st.markdown("Ask any question from your uploaded PDFs and get instant answers!")
st.divider()

# Input
question = st.text_input("🔍 Enter your question:", placeholder="e.g. What is Artificial Intelligence?")

col1, col2 = st.columns([1, 4])
with col1:
    search_btn = st.button("Ask Now ➤", use_container_width=True)

if search_btn:
    if question.strip() == "":
        st.warning("⚠️ Please enter a question first!")
    else:
        with st.spinner("Searching through your PDFs..."):
            result = subprocess.run(
                ["python", "query_data.py", question],
                capture_output=True, text=True
            )
            output = result.stdout

            if "Sources:" in output:
                parts = output.split("Sources:")
                response_text = parts[0].replace("Response:", "").strip()
                sources_text = parts[1].strip()
            else:
                response_text = output.strip()
                sources_text = "N/A"

        # Response box
        st.success("✅ Answer Found!")
        st.markdown("### 💬 Answer")
        st.info(response_text)

        # Sources box
        st.markdown("### 📚 Sources")
        sources_list = sources_text.strip("[]").replace("'", "").split(",")
        for i, src in enumerate(sources_list, 1):
            src = src.strip()
            if src:
                # Parse filename and page
                parts = src.split(":")
                filename = parts[0].replace("data\\", "").strip()
                page = parts[1].strip() if len(parts) > 1 else "?"
                st.markdown(f"**{i}.** 📄 `{filename}` — Page **{page}**")

        st.divider()
        st.caption("Powered by RAG (Retrieval Augmented Generation) + ChromaDB")