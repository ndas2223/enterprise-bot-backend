from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.modules import Module
from app.models.questions import Question
from app.services.reservation_service import preview_data, confirm_reservation


router = APIRouter(prefix="/bot", tags=["Bot"])


# Get Active Modules
@router.get("/modules")
def get_modules(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(Module).filter(Module.active == True).all()


# Get Questions by Module
@router.get("/questions/{module_id}")
def get_questions(
    module_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(Question).filter(
        Question.module_id == module_id,
        Question.active == True
    ).all()







@router.post("/preview/{question_id}")
def preview(
    question_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return preview_data(db, question_id)

from pydantic import BaseModel


class ConfirmRequest(BaseModel):
    question_id: int
    preview_key: str


@router.post("/confirm")
def confirm(
    request: ConfirmRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return confirm_reservation(
        db,
        request.question_id,
        user["username"],
        request.preview_key
    )


@router.get("/modules")
def get_modules(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    modules = db.query(Module).filter(Module.active == True).all()

    return [
        {
            "id": module.id,
            "name": module.name
        }
        for module in modules
    ]



from app.models.questions import Question
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
import json
from app.services.excel_service import generate_excel_options


@router.get("/module/{module_id}/start")
def start_module(module_id: int, db: Session = Depends(get_db)):

    question = db.query(Question).filter(
        Question.module_id == module_id,
        Question.is_root == True,
        Question.active == True
    ).first()

    if not question:
        raise HTTPException(status_code=404, detail="Root question not found")

    # 🔥 NEW LOGIC
    if question.data_source_id:
        options = generate_excel_options(question)
    else:
        options = json.loads(question.options_json) if question.options_json else []

    return {
        "id": question.id,
        "question_text": question.question_text,
        "question_type": question.question_type,
        "options": options
    }



from app.models.question_flows import QuestionOptionFlow
from app.services.excel_service import generate_excel_options
import json

@router.post("/next")
def next_question(
    question_id: int,
    selected_option: str,
    db: Session = Depends(get_db)
):

    flow = db.query(QuestionOptionFlow).filter(
        QuestionOptionFlow.question_id == question_id,
        QuestionOptionFlow.option_value == selected_option
    ).first()

    if not flow:
        return {"message": "Flow ended"}

    next_q = db.query(Question).filter(
        Question.id == flow.next_question_id,
        Question.active == True
    ).first()

    if not next_q:
        raise HTTPException(status_code=404, detail="Next question not found")

    # 🔥 Dynamic Option Logic
    if next_q.data_source_id:
        options = generate_excel_options(next_q)
    else:
        options = json.loads(next_q.options_json) if next_q.options_json else []

    return {
        "id": next_q.id,
        "question_text": next_q.question_text,
        "question_type": next_q.question_type,
        "options": options
    }


from pydantic import BaseModel
from app.services.reservation_service import preview_data


class FlowPreviewRequest(BaseModel):
    question_id: int
    filters: dict


@router.post("/preview-from-flow")
def preview_from_flow(
    request: FlowPreviewRequest,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    # You can later enhance this to build dynamic filter
    return preview_data(db, request.question_id)