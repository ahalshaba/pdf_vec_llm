from abc import ABC
import logging
from typing import List

from app.pdf_mongo_repository import PdfMongoDbConnexion
from app.doc_pdf import DocPdf 

logger = logging.getLogger(__name__)

class PdfMongoService(ABC):
    #inject pdf in dataset
    def inject_pdf_in_ds(pdf: DocPdf)-> DocPdf:
        pass
    def get_all_docs_pdf(self)-> List[DocPdf]:
        pass
class PdfMongoServiceImpl(PdfMongoService):
    
    def __init__(self, pdf_repo: PdfMongoDbConnexion):
        self.__pdf_repo = pdf_repo
        
    # redefinition de l'injection dans dataset pour une base mongo
    async def inject_pdf_in_ds(self,pdf: DocPdf)-> DocPdf:
        result = await self.__pdf_repo.add_document(pdf)
        return result
    
    async def get_all_docs_pdf(self)-> List[DocPdf]:
        return await self.__pdf_repo.get_all_docs_pdf()
