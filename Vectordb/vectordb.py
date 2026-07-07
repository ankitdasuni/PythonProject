from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings

class VectorDB:
    def __init__(self,embedding_model):
        self.embedding = embedding_model
        self.db = None
    def store(self,chunks:list):
        """Takes a list of chunks and stores it in the database"""
        self.db = FAISS.from_documents(chunks,self.embedding)
        return self.db
    def save(self,path:str ="Vectordb/faiss_index"):
       """Saves the vectors to the database"""
        self.db.save_local(path)
        print(f"Saved to {path}")
    def load(self,path:str ="Vectordb/faiss_index"):
        """Loads the vectors from the database"""
        self.db = FAISS.load_local(
            path,
            self.embedding,
            allow_dangerous_deserialization=True
        )

