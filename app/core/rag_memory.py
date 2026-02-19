import os
import chromadb
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="jarvis_memory")


def embed(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


def add_memory(text: str):
    vector = embed(text)
    collection.add(
        documents=[text],
        embeddings=[vector],
        ids=[str(hash(text))]
    )


def retrieve_context(query: str, n_results=5):
    vector = embed(query)
    results = collection.query(
        query_embeddings=[vector],
        n_results=n_results
    )
    return "\n".join(results["documents"][0]) if results["documents"] else ""
