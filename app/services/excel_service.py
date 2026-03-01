import pandas as pd
import json


def generate_excel_options(question):
    """
    Reads Excel based on question configuration
    and returns dynamic options list.
    """

    if not question.data_source:
        return []

    file_path = question.data_source.file_path
    sheet_name = question.sheet_name

    df = pd.read_excel(file_path, sheet_name=sheet_name)

    # Apply filter if exists
    if question.filter_logic:
        try:
            df = df.query(question.filter_logic)
        except Exception:
            pass

    # Extract first column from columns_json
    columns = json.loads(question.columns_json)
    main_column = columns[0]

    if main_column not in df.columns:
        return []

    options = df[main_column].astype(str).unique().tolist()

    return options