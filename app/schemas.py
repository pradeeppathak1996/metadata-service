from pydantic import BaseModel
from typing import List, Dict

class DatasetCreate(BaseModel):
    fqn: str
    columns: Dict[str, str]

class LineageCreate(BaseModel):
    upstream: str
    downstream: str