import os
from dotenv import load_dotenv

load_dotenv()

IBM_API_URL = os.getenv("IBM_API_URL")
IBM_PROJECT_ID = os.getenv("IBM_PROJECT_ID")
MODEL_ID = os.getenv("MODEL_ID")
EMBEDDING_MODEL_ID = os.getenv("EMBEDDING_MODEL_ID")
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 200))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 20))
