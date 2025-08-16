import shutil
from typing import List
from app.doc_pdf import DocPdf
from app.llm_service import LLMService
from app.pdf_cawl_service import PdfCrawlService
from pathlib import Path
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse

import logging
logger = logging.getLogger(__name__)




class PdfApis:
    def __init__(self, pdf_service: PdfCrawlService, llm_service: LLMService):
        self.__pdf_service = pdf_service
        self.router = APIRouter(prefix="/llm_pdf", tags=["LLM_PDF"])
        self._llm_service = llm_service
        self._add_routes()
    
    def _add_routes(self):
        @self.router.post("/add_pdf")
        async def inject_pdf(file: UploadFile = File(...)):
            
            dest = await self.__pdf_service.pdf_to_mongo_docs(file)
            return {"saved": {dest}}
        
        @self.router.get("/vectorization")
        async def get_all_pdf_docs():
            result = await self.__pdf_service.get_all_pdf_docs()
            print(f"result {result}")
            if result:
                return JSONResponse(
                    status_code=200,
                    content={"status": "success", "message": "Document inséré avec succès"}
                    )
            else:
                logger.error(f"La vectorisation a un souci")
                return JSONResponse(
                    status_code=500,
                    content={"status": "error", "message": "aucune mise à jour"}
                )
                

        
        @self.router.post("/chat_llm")
        def ask_llm(ask: str):
            result = self._llm_service.ask(ask)
            return result

        
        #@self.router.post("/ask_llm")
        #def ask_llm(ask: str) -> str:
        #    quand je pose la question j appelle la classe agent
        #    qui prend ma question 
        #    pass