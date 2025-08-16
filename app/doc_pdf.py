from ast import alias
from datetime import datetime
from pydoc import text
from typing import Optional
from bson import ObjectId
from pydantic import BaseModel, Field,GetCoreSchemaHandler
from pydantic_core import core_schema

class PyObjectId(ObjectId):
    @classmethod
    def __get_pydantic_core_schema__(cls, source_type, handler: GetCoreSchemaHandler):
        return core_schema.no_info_plain_validator_function(cls.validate)

    @classmethod
    def validate(cls, value):
        if not ObjectId.is_valid(value):
            raise ValueError("Invalid ObjectId")
        return ObjectId(str(value))

class DocPdf(BaseModel):
    id : str = Field(None, alias="_id")
    doc_id: str
    page: int 
    source: str
    text_raw: str
    ts: datetime

    class Config:
        allow_population_by_field_text_raw = True
        json_encoders = {ObjectId: str}