import os
import logging
from langchain_ollama import OllamaEmbeddings

from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")
MONGO_URL = os.getenv("MONGO_URL")
MONGO_DB = os.getenv("MONGO_DB")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION")
EMBEDING_MODEL = os.getenv("EMBEDING_MODEL")
MODEL_OLLAMA = os.getenv("MODEL_OLLAMA")
DB_LOCATION = "./chroma_langchain_db"

logging.basicConfig(
    level=logging.INFO,  # ou INFO en prod
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)