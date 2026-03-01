from sqlalchemy.orm import Session

from app.models.modules import Module
from app.models.data_sources import DataSource
from app.models.questions import Question


# ---------------------------
# CREATE MODULE
# ---------------------------
def create_module(db: Session, name: str, description: str):
    existing = db.query(Module).filter(Module.name == name).first()
    if existing:
        return {"error": "Module already exists"}

    module = Module(
        name=name,
        description=description
    )

    db.add(module)
    db.commit()
    db.refresh(module)

    return module


# ---------------------------
# CREATE DATA SOURCE
# ---------------------------
def create_datasource(db: Session, name: str, file_path: str, type: str):
    existing = db.query(DataSource).filter(DataSource.name == name).first()
    if existing:
        return {"error": "Data source already exists"}

    datasource = DataSource(
        name=name,
        file_path=file_path,
        type=type
    )

    db.add(datasource)
    db.commit()
    db.refresh(datasource)

    return datasource


# ---------------------------
# CREATE QUESTION
# ---------------------------
def create_question(
    db: Session,
    question_text: str,
    module_id: int,
    data_source_id: int,
    sheet_name: str,
    columns_json: str,
    filter_logic: str | None,
    reserve_flag: bool
):
    question = Question(
        question_text=question_text,
        module_id=module_id,
        data_source_id=data_source_id,
        sheet_name=sheet_name,
        columns_json=columns_json,
        filter_logic=filter_logic,
        reserve_flag=reserve_flag,
        active=True
    )

    db.add(question)
    db.commit()
    db.refresh(question)

    return question


# ---------------------------
# UPDATE QUESTION STATUS
# ---------------------------
def update_question_status(db: Session, question_id: int, active: bool):
    question = db.query(Question).filter(Question.id == question_id).first()

    if not question:
        return {"error": "Question not found"}

    question.active = active
    db.commit()
    db.refresh(question)

    return question


from app.models.question_flows import QuestionOptionFlow

def create_flow(db, question_id, option_value, next_question_id):

    # Prevent self-loop
    if question_id == next_question_id:
        return {"error": "Question cannot point to itself"}

    flow = QuestionOptionFlow(
        question_id=question_id,
        option_value=option_value,
        next_question_id=next_question_id
    )

    db.add(flow)
    db.commit()
    db.refresh(flow)

    return flow