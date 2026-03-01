from pydantic import BaseModel

class FlowCreate(BaseModel):
    question_id: int
    option_value: str
    next_question_id: int