from pydantic import BaseModel


# ----------------------
# MODULE
# ----------------------

class ModuleCreate(BaseModel):
    name: str
    description: str


# ----------------------
# DATA SOURCE
# ----------------------

class DataSourceCreate(BaseModel):
    name: str
    file_path: str
    type: str  # EXCEL for now


# ----------------------
# QUESTION
# ----------------------

class QuestionCreate(BaseModel):
    question_text: str
    module_id: int
    data_source_id: int
    sheet_name: str
    columns_json: str
    filter_logic: str | None = None
    reserve_flag: bool = True


# ----------------------
# QUESTION STATUS UPDATE
# ----------------------

class QuestionStatusUpdate(BaseModel):
    active: bool