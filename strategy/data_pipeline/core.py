import time

def get_last_row_num(sheet_name,service, spreadsheet_id):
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

def update_supsheet(service, spreadsheet_id, sheet_id, row_num):
    if row_num < 2:
        print("行数不足，跳过复制")
        return
    src_row_index = row_num - 1   # 上一行
    dst_row_index = row_num   # 当前行
    request_body = {
        "requests": [
            {
                "copyPaste": {
                    "source": {
                        "sheetId": sheet_id,
                        "startRowIndex": src_row_index,
                        "endRowIndex": src_row_index + 1,
                        "startColumnIndex": 0,
                        "endColumnIndex": 9
                    },
                    "destination": {
                        "sheetId": sheet_id,
                        "startRowIndex": dst_row_index,
                        "endRowIndex": dst_row_index + 1,
                        "startColumnIndex": 0,
                        "endColumnIndex": 9
                    },
                    "pasteType": "PASTE_NORMAL"
                }
            }
        ]
    }
    service.spreadsheets().batchUpdate(
        spreadsheetId=spreadsheet_id,
        body=request_body
    ).execute()
    time.sleep(20)