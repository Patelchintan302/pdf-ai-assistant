import os
import json
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_classic.chains import RetrievalQA

class ModelLoader:
    def __init__(self, config_path="config.json"):
        """
        Initializes the model loader by reading settings from config.json.
        """

        if not os.path.exists(config_path):
            raise FileNotFoundError(f"Config file not found at {config_path}")
            
        with open(config_path, "r") as f:
            self.config = json.load(f)
        

        self.api_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

    def load_llm(self):
        """
        Loads the LLM and wraps it in ChatHuggingFace to handle 
        the 'conversational' task requirements of modern providers.
        """
        llm = HuggingFaceEndpoint(
            repo_id=self.config["llm_model"],
            huggingfacehub_api_token=self.api_token,
            task="text-generation", 
            temperature=0.7,
            max_new_tokens=512,
            timeout=300
        )
        

        chat_model = ChatHuggingFace(llm=llm)
        return chat_model

    def create_qa_chain(self, vector_store):
        """
        Combines the Chat Model and the Vector Store into a RetrievalQA chain.
        """
        chat_llm = self.load_llm()
        
        qa_chain = RetrievalQA.from_chain_type(
            llm=chat_llm,
            chain_type="stuff",
            retriever=vector_store.as_retriever(search_kwargs={"k": 3}),
            return_source_documents=True
        )
        return qa_chain