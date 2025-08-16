from typing import List
from app.doc_pdf import DocPdf
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from app.meta_singleton import MetaSingleton
import logging
logger = logging.getLogger(__name__)


class PdfMongoDbConnexion(metaclass=MetaSingleton):
    

    def __init__(self, MONGO_URI: str, MONGO_DB: str, MONGO_COLLECTION):
        print(MONGO_URI)
        self.__client = AsyncIOMotorClient(MONGO_URI)
        self.__db = self.__client[MONGO_DB]
        self.__collection = self.__db[MONGO_COLLECTION]
    
    async def add_document(self,doc: DocPdf)->DocPdf:
        payload = doc.model_dump(by_alias=True)
        if payload.get("_id") is None:
        # soit un ObjectId, soit un str — choisis une convention et garde-la partout
        # payload["_id"] = ObjectId()
            payload["_id"] = doc.id or str(ObjectId())
        result = await self.__collection.replace_one({"_id": payload["_id"]}, payload, upsert=True)
        
        if result.upserted_id is None:
            logger.info(f"le document {doc} a été mise à jour")
        else: 
            logger.info(f"le document {doc} a été rajouté dans la base")
            doc.id = result.upserted_id
        return doc
    
    async def get_all_docs_pdf(self)->List[DocPdf]:
        cursor = self.__collection.find({})   
        result = await cursor.to_list(length=None)
        return [DocPdf(**doc) for doc in result]



        
    