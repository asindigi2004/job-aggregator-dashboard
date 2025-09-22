# MongoDB model,pydantic model for input/output validation
from pydantic import BaseModel
from typing import List

class Job(BaseModel):
    title:str
    company:str
    location:str
    skills:List[str]
    source:str