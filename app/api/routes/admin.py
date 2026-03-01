from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.modules import Module
from app.schemas.flow import FlowCreate
from app.services.admin_service import create_flow

from app.api.deps import get_db, require_role
from app.schemas.admin import (
    ModuleCreate,
    DataSourceCreate,
    QuestionCreate,
    QuestionStatusUpdate
)

from app.services.admin_service import (
    create_module,
    create_datasource,
    create_question,
    update_question_status
)


router = APIRouter(
    prefix="/admin",
    tags=["Admin"],
    dependencies=[Depends(require_role("ADMIN"))]
)


@router.post("/modules")
def create_module_route(
    request: ModuleCreate,
    db: Session = Depends(get_db)
):
    result = create_module(
        db,
        name=request.name,
        description=request.description
    )

    if isinstance(result, dict) and "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])

    return result





@router.post("/datasources")
def create_datasource_route(
    request: DataSourceCreate,
    db: Session = Depends(get_db)
):
    result = create_datasource(
        db,
        name=request.name,
        file_path=request.file_path,
        type=request.type
    )

    if isinstance(result, dict) and "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])

    return result


@router.post("/questions")
def create_question_route(
    request: QuestionCreate,
    db: Session = Depends(get_db)
):
    return create_question(
        db,
        question_text=request.question_text,
        module_id=request.module_id,
        data_source_id=request.data_source_id,
        sheet_name=request.sheet_name,
        columns_json=request.columns_json,
        filter_logic=request.filter_logic,
        reserve_flag=request.reserve_flag
    )


@router.put("/questions/{question_id}/status")
def update_question_status_route(
    question_id: int,
    request: QuestionStatusUpdate,
    db: Session = Depends(get_db)
):
    result = update_question_status(
        db,
        question_id=question_id,
        active=request.active
    )

    if isinstance(result, dict) and "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])

    return result


@router.get("/modules")
def get_modules(db: Session = Depends(get_db)):
    modules = db.query(Module).all()

    return [
        {
            "id": module.id,
            "name": module.name,
            "active": module.active
        }
        for module in modules
    ]

@router.post("/flow")
def create_flow_route(
    request: FlowCreate,
    db: Session = Depends(get_db)
):
    result = create_flow(
        db,
        question_id=request.question_id,
        option_value=request.option_value,
        next_question_id=request.next_question_id
    )

    if isinstance(result, dict) and "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])

    return result