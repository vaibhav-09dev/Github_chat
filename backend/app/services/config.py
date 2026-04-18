import os
from dotenv import load_dotenv
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

load_dotenv()
apiKey=os.getenv("Pinecone_Api_Key")
pc=Pinecone(api_key=apiKey)
index=pc.Index("gitchat")

model=SentenceTransformer("BAAI/bge-small-en")

def embeedings(text):
    return model.encode(text).tolist()

print(index)

