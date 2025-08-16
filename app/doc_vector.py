
from datetime import datetime


class Metadata:
    id: str
    stm: str
    dc: datetime

class DocVector:
    id: str
    page_content: str
    metadata: Metadata


