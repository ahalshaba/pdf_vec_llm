import shutil
from typing import List
from xmlrpc.client import Boolean

from app.vectorization import VectorService 
from app.doc_pdf import DocPdf
from app.pdf_service import PdfMongoService
from pathlib import Path
from typing import Dict, List
from datetime import datetime, timezone
from pypdf import PdfReader
from fastapi import UploadFile, File
from fastapi.responses import JSONResponse

BASE = Path(__file__).resolve().parent.parent
PDF_DIR = BASE / "data" / "pdf"
PDF_DIR.mkdir(parents=True, exist_ok=True)

class PdfCrawlService:
    async def pdf_to_mongo_docs(file: UploadFile) -> str:
        pass
    async def get_all_pdf_docs(self)-> Boolean:
        pass

class PdfCrawlServiceImpl(PdfCrawlService):
    def __init__(self,pdf_mongo_ser: PdfMongoService, vector_service: VectorService):
        super().__init__()
        self.__pdf_mongo_ser = pdf_mongo_ser
        self._vector_service = vector_service
        
    #convertion file to list docs and inject to mongodb
    async def pdf_to_mongo_docs(self, file: UploadFile = File(...))-> str:
        dest = self.__upload_file(file)
        docs = self.__pdf_to_docs(dest )
        for doc in docs:
            await self.__pdf_mongo_ser.inject_pdf_in_ds(doc)
        return dest
    
    # get all docs and inject to chromadb
    async def get_all_pdf_docs(self)-> Boolean:
        result = await self.__pdf_mongo_ser.get_all_docs_pdf()
        ol = self._vector_service.vector_embedding(result)
        return ol 
        
        
    def _doc_key(self,doc_id: str, page: int) -> str:
        return f"{doc_id}:{page:05d}"   
    
    # get docs from uploaded file
    def __pdf_to_docs(self, dest: str)->List[DocPdf]:
        docs = []
        pdf = Path(dest)
        reader = PdfReader(str(pdf))
        
        doc_id=pdf.stem
        inserted = 0
        for i, page in enumerate(reader.pages, start=1):
            doc_id_ = self._doc_key(doc_id,i)
            text = page.extract_text() or ""
            doc = DocPdf(_id=doc_id_,doc_id=doc_id,page= i, source=str(pdf),text_raw = text,ts= datetime.now(timezone.utc))
            inserted += 1
            docs.append(doc)
        return docs
    
    def __upload_file(self, file: UploadFile) -> str:
        if not file.filename.lower().endswith(".pdf"):
                print("error")
        dest = PDF_DIR / file.filename
        with dest.open("wb") as f:
            shutil.copyfileobj(file.file, f)
        return dest