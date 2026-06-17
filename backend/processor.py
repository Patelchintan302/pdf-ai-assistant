import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter 
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

class PDFProcessor:
    def __init__(self, chunk_size=1000, chunk_overlap=200):
       
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len
        )

    def process_multiple_pdfs(self, file_paths):
        """
        Reads multiple PDFs, splits them into chunks, and creates one master index.
        """
        all_chunks = []
        
        try:
            for file_path in file_paths:
                loader = PyPDFLoader(file_path)
                pages = loader.load()
                
                chunks = self.text_splitter.split_documents(pages)
                all_chunks.extend(chunks)
            
            
            vector_store = FAISS.from_documents(all_chunks, self.embeddings)
            
            
            if not os.path.exists("vector_store"):
                os.makedirs("vector_store")
                
            index_path = os.path.join("vector_store", "faiss_index")
            vector_store.save_local(index_path)
            
            return vector_store
            
        except Exception as e:
            print(f"Error processing multiple PDFs: {e}")
            return None