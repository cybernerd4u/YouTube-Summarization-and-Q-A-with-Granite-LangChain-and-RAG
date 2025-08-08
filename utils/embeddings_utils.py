from config import IBM_API_URL, IBM_PROJECT_ID, EMBEDDING_MODEL_ID
from langchain_ibm import WatsonxEmbeddings
from langchain_community.vectorstores import FAISS
from ibm_watsonx_ai import Credentials

credentials = Credentials(url=IBM_API_URL)

def get_embeddings():
    return WatsonxEmbeddings(
        model_id=EMBEDDING_MODEL_ID,
        url=IBM_API_URL,
        project_id=IBM_PROJECT_ID
    )

def build_faiss_index(chunks, embedding_model):
    return FAISS.from_texts(chunks, embedding_model)
