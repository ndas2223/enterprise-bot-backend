from pydantic import BaseModel


class ModuleCreate(BaseModel):
    name: str


class ModuleResponse(BaseModel):
    id: int
    name: str
    active: bool

    class Config:
        orm_mode = True