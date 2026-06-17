import streamlit as st
import os
import uuid
from dotenv import load_dotenv
load_dotenv()
from backend.processor import PDFProcessor
from backend.model_loader import ModelLoader

# 1. Page Configuration
st.set_page_config(page_title="Pro AI PDF Assistant", page_icon="🤖", layout="wide")

for folder in ["data", "vector_store"]:
    if not os.path.exists(folder):
        os.makedirs(folder)

if 'processor' not in st.session_state:
    st.session_state.processor = PDFProcessor()
if 'model_loader' not in st.session_state:
    st.session_state.model_loader = ModelLoader()


if "sessions" not in st.session_state:
    st.session_state.sessions = {} # Structure: {id: {"name": str, "messages": [], "files": []}}


if "current_session_id" not in st.session_state:
    new_id = str(uuid.uuid4())
    st.session_state.current_session_id = new_id
    st.session_state.sessions[new_id] = {
        "name": "New Chat",
        "messages": [],
        "files": []
    }

def start_new_chat():
    """Resets the UI for a brand new conversation thread."""
    new_id = str(uuid.uuid4())
    st.session_state.current_session_id = new_id
    st.session_state.sessions[new_id] = {"name": "New Chat", "messages": [], "files": []}
    # Clear the active chain until new files are selected/processed
    if 'qa_chain' in st.session_state:
        del st.session_state.qa_chain
    if 'last_selection_id' in st.session_state:
        del st.session_state.last_selection_id

# 2. Sidebar: History, Upload & Selection
with st.sidebar:
    st.button("➕ Start New Chat", on_click=start_new_chat, use_container_width=True)
    
    st.divider()
    st.subheader("📜 Chat History")
    for sess_id, sess_data in st.session_state.sessions.items():
        button_label = f"💬 {sess_data['name'][:25]}..."
        if st.button(button_label, key=f"btn_{sess_id}", use_container_width=True):
            st.session_state.current_session_id = sess_id
            if 'last_selection_id' in st.session_state:
                del st.session_state.last_selection_id
    
    st.divider()
    st.subheader("📂 Upload Documents")
    uploaded_files = st.file_uploader("Add PDFs to this chat", type="pdf", accept_multiple_files=True)
    
    if uploaded_files:
        new_file_names = sorted([f.name for f in uploaded_files])
        

        for uploaded_file in uploaded_files:
            path = os.path.join("data", uploaded_file.name)
            if not os.path.exists(path):
                with open(path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
        

        st.session_state.sessions[st.session_state.current_session_id]["files"] = new_file_names

        st.session_state.sessions[st.session_state.current_session_id]["name"] = f"Chat: {', '.join(new_file_names)}"



    current_session = st.session_state.sessions[st.session_state.current_session_id]
    available_files = current_session["files"]
    
    if available_files:
        st.write("🎯 **AI Focus (Toggle Files):**")
        selected_file_paths = []
        
        for f_name in available_files:
            cb_key = f"cb_{f_name}_{st.session_state.current_session_id}"
            if st.checkbox(f_name, value=True, key=cb_key):
                selected_file_paths.append(os.path.join("data", f_name))
        


        if selected_file_paths:
            selection_hash = "-".join(sorted(selected_file_paths))
            


            if "last_selection_id" not in st.session_state or st.session_state.last_selection_id != selection_hash:
                with st.spinner("🔄 Re-indexing selected files..."):
                    vs = st.session_state.processor.process_multiple_pdfs(selected_file_paths)
                    st.session_state.qa_chain = st.session_state.model_loader.create_qa_chain(vs)
                    st.session_state.last_selection_id = selection_hash
                st.success("AI is now focusing on selected files!")
        else:
            st.warning("⚠️ No files selected. AI has no context to answer.")
            if 'qa_chain' in st.session_state:
                del st.session_state.qa_chain

# 3. Main Chat Interface
current_session = st.session_state.sessions[st.session_state.current_session_id]
st.title(f"🤖 {current_session['name']}")


for message in current_session["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Ask about your selected documents..."):


    current_session["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if 'qa_chain' in st.session_state:
        with st.chat_message("assistant"):
            with st.spinner("Analyzing selected documents..."):
                try:
                    response = st.session_state.qa_chain.invoke({"query": prompt})
                    answer = response["result"]
                    st.markdown(answer)
                    current_session["messages"].append({"role": "assistant", "content": answer})
                except Exception as e:
                    st.error(f"AI Connection Error: {str(e)}")
    else:
        st.error("Please select at least one document in the sidebar.")