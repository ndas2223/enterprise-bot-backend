import json
import pandas as pd
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models.questions import Question
from app.models.reservations import Reservation

def mask_value(value: str) -> str:
    """
    Masks middle portion of a string.
    Example: 9876543210 → 98XXXX3210
    """
    if len(value) <= 6:
        return "XXXX"

    return value[:2] + "XXXX" + value[-4:]


def preview_data(db: Session, question_id: int):
    """
    Step 1: Fetch available data WITHOUT reserving.
    """

    # Fetch question configuration
    question = db.query(Question).filter(
        Question.id == question_id,
        Question.active == True
    ).first()

    if not question:
        return {"error": "Invalid question"}

    # Load Excel
    file_path = question.data_source.file_path
    sheet_name = question.sheet_name

    df = pd.read_excel(file_path, sheet_name=sheet_name)

    # Apply filter logic
    if question.filter_logic:
        df = df.query(question.filter_logic)

    if df.empty:
        return {"error": "No data available"}

    # Get already permanently reserved keys
    reserved_keys = db.query(Reservation.reserved_key).filter(
        Reservation.question_id == question_id
    ).all()

    reserved_set = {r[0] for r in reserved_keys}

    columns = json.loads(question.columns_json)
    unique_key_column = columns[0]

    # Find first non-reserved row
    for _, row in df.iterrows():

        key_value = str(row[unique_key_column])

        if key_value in reserved_set:
            continue

        return {
            "masked_value": mask_value(key_value),
            "preview_key": key_value,  # temporarily sent to frontend
            "columns": {col: row[col] for col in columns}
        }

    return {"error": "All data already reserved"}

def confirm_reservation(db: Session, question_id: int, username: str, key_value: str):
    """
    Step 2: Permanently reserve after user confirmation.
    """

    new_reservation = Reservation(
        question_id=question_id,
        username=username,
        reserved_key=key_value
    )

    try:
        db.add(new_reservation)
        db.commit()
        db.refresh(new_reservation)

        return {"message": "Reservation successful"}

    except IntegrityError:
        db.rollback()
        return {"error": "This data is already reserved by another user"}