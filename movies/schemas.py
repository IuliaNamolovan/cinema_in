from pydantic import BaseModel

class MovieCreate(BaseModel):
    pass

class MovieRead(BaseModel):
    id: int
    title: str