from pydantic import BaseModel


class DataSourceCreate(BaseModel):
    name: str
    type: str
    file_path: str


class DataSourceResponse(BaseModel):
    id: int
    name: str
    type: str
    file_path: str
    active: bool

    class Config:
        orm_mode = True