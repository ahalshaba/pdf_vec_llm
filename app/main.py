import asyncio
from datetime import datetime, timezone
from app import DB_LOCATION, EMBEDING_MODEL, MODEL_OLLAMA, MONGO_COLLECTION, MONGO_DB, MONGO_URL
from app.doc_pdf import DocPdf
from app.llm_service import LLMServiceOllama
from app.pdf_apis import PdfApis
from app.pdf_cawl_service import PdfCrawlServiceImpl
from app.pdf_mongo_repository import PdfMongoDbConnexion
from app.pdf_service import PdfMongoServiceImpl
from app.vectorization import VectorServiceChromaDb
from bson import ObjectId
from fastapi import FastAPI



app = FastAPI()
pdf_mongo_repo = PdfMongoDbConnexion(MONGO_URL, MONGO_DB, MONGO_COLLECTION)
pdf_mongo_ser = PdfMongoServiceImpl(pdf_mongo_repo)
vector_service = VectorServiceChromaDb("pdf_vector",DB_LOCATION,EMBEDING_MODEL)
pdf_crawl_ser = PdfCrawlServiceImpl(pdf_mongo_ser, vector_service)
llm_service = LLMServiceOllama(vector_service,MODEL_OLLAMA)
pdf_apis = PdfApis(pdf_crawl_ser,llm_service)
app.include_router(pdf_apis.router)




