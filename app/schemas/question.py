from pydantic import BaseModel


class QuestionCreate(BaseModel):
    module_id: int
    question_text: str
    data_source_id: int
    sheet_name: str
    filter_logic: str
    columns_json: str
    reserve_flag: bool


class QuestionResponse(BaseModel):
    id: int
    question_text: str
    reserve_flag: bool
    active: bool

    class Config:
        orm_mode = True