from data_pipeline.config import SHEET_CONFIG
import time

def get_last_row_num(sheet_name,service, spreadsheet_id):
    #取A列最后一行有数据的行号
    result = service.spreadsheets().values().get(
        spreadsheetId=spreadsheet_id,
        range=f"{sheet_name}!A:A"
    ).execute()
    values = result.get("values", [])
    return len(values)

def get_sheet_id(service, spreadsheet_id, sheet_name):
    meta = service.spreadsheets().get(
        spreadsheetId=spreadsheet_id
    ).execute()

    for sheet in meta["sheets"]:
        if sheet["properties"]["title"] == sheet_name:
            return sheet["properties"]["sheetId"]

    raise ValueError(f"找不到sheet: {sheet_name}")