# 🤖 Pro AI PDF Assistant

An interactive, multi-document PDF Chat Assistant built with **Streamlit**, **LangChain**, and **FAISS**. This application allows users to upload multiple PDF files, select/toggle which documents the AI should focus on, maintain chat session history, and retrieve context-aware answers from an LLM.

---

## 🌟 Key Features

- **📂 Multi-Document Upload & Processing:** Upload multiple PDF documents simultaneously.
- **🎯 AI Focus Selection (Dynamic Re-indexing):** Toggle specific documents on/off in real-time. The vector store automatically updates to only search inside selected PDFs.
- **💬 Conversational Memory & Chat History:** Create multiple chat sessions (like ChatGPT), switch between them, and retain chat history.
- **⚡ Local Vector Store:** Fast similarity search powered by **FAISS** and **HuggingFace Sentence-Transformers**.
- **🧠 Custom Configurations:** Customize chunk size, overlap, and models using `config.json`.

---

## 🛠️ Technology Stack

- **Frontend UI:** [Streamlit](https://streamlit.io/)
- **RAG & Orchestration:** [LangChain](https://www.langchain.com/) & [LangChain Community](https://github.com/langchain-ai/langchain)
- **Vector Search Database:** [FAISS (Facebook AI Similarity Search)](https://github.com/facebookresearch/faiss)
- **Embeddings Model:** `sentence-transformers/all-MiniLM-L6-v2` (via HuggingFace)
- **LLM Provider:** Customizable (Defaulting to `Llama-3.1-8B-Instruct` or HuggingFace endpoints)
- **PDF Parser:** PyPDF

---

## 📁 Project Structure

```text
pdf-ai-assistant/
├── app.py                 # Streamlit main entry point and UI logic
├── config.json            # Model configurations and chunking parameters
├── requirements.txt       # Project dependencies
├── backend/
│   ├── __init__.py
│   ├── model_loader.py    # Handles LLM loading and QA chain creation
│   └── processor.py       # Handles PDF parsing, chunking, and FAISS indexing
├── utils/                 # Auxiliary helper scripts
├── data/                  # Uploaded PDF repository (auto-created, git-ignored)
└── vector_store/          # Saved FAISS index databases (auto-created, git-ignored)
```

---

## 🚀 Quick Start & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/pdf-ai-assistant.git
cd pdf-ai-assistant
```

### 2. Set Up a Virtual Environment (Optional but Recommended)
On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```
On macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
Create a `.env` file in the root directory and add your HuggingFace API Token (or other necessary LLM keys):
```env
HUGGINGFACEHUB_API_TOKEN=your_huggingface_api_token_here
```

### 5. Run the Application
```bash
streamlit run app.py
```

---

## ⚙️ Configuration

You can easily adjust the indexing parameters and models by modifying [config.json](file:///C:/Users/patel/Desktop/pdf-ai-assistant/config.json):

```json
{
  "embedding_model": "sentence-transformers/all-MiniLM-L6-v2",
  "chunk_size": 1000,
  "chunk_overlap": 200,
  "llm_model": "meta-llama/Llama-3.1-8B-Instruct"
}
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request or open an Issue if you have suggestions for new features, bug fixes, or performance enhancements.

---

## 📄 License

This project is licensed under the MIT License.
