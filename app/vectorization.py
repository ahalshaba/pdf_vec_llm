
from abc import abstractmethod
import base64
from typing import List, TypeVar
from xmlrpc.client import Boolean
from app.clean import clean_text
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

#embeddings = OllamaEmbeddings(model="mxbai-embed-large")
#db_location = "./chroma_langchain_db"

from app.doc_pdf import DocPdf
from app.doc_vector import DocVector

T = TypeVar('T')
E = TypeVar('E')
M = TypeVar('M')
class VectorService:
    @abstractmethod
    def vector_embedding(docs: T) ->Boolean :
        pass

class VectorServiceChromaDb(VectorService):
    def __init__(self, collection_name: str,db_location: str, embeddings_model: str, search_kwargs: str=3):
        super().__init__()
        self._db_location = db_location
        self._embeddings = OllamaEmbeddings(model=embeddings_model)
        self._verctor_store = Chroma(
                collection_name = collection_name,
                persist_directory=db_location,
                embedding_function=self._embeddings
            )
        self._retriever = self._verctor_store.as_retriever(search_kwargs={"k": search_kwargs})
    
    

    
    
    def vector_embedding(self,docs: List[DocPdf])->Boolean:
        documents = []
        ids = []
        for doc in docs:
            idb64= base64.b64encode(str(doc.id).encode("utf-8")).decode("utf-8") 
            document = Document(
                page_content=clean_text(doc.text_raw) ,
                metadata = {"id": idb64, "date": str(doc.ts)},
                id= idb64
            )
            ids.append(str(idb64))
            documents.append(document)
        before = len(self._verctor_store.get()["ids"])
        self._verctor_store.add_documents(documents= documents, ids=ids)
        after = len(self._verctor_store.get()["ids"])
        print(f"after {after}")
        print(f"before {before}")
        print(f"len(ids)  {len(ids) }")
        ok = (after - before) == len(ids) 
        return ok
    
    
    def retrieve(self,question: str)-> List[Document]:
        return self._retriever.invoke(question)

        
         

