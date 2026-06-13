from market.sheets import get_last_row_num,get_sheet_id

def get_signals(service,job,frequency):
    if frequency == "daily":
        sub_sheet_name = "Returns"
        signal_columns = job["daily_signal_columns"]
    elif frequency == "weekly":
        sub_sheet_name = "Weekly_Prices"
        signal_columns = job["weekly_signal_columns"]
    else:
        raise ValueError(f"不支持的 frequency: {frequency}")
        
    spreadsheet_id = job["spreadsheet_id"]
    last_row = get_last_row_num(sub_sheet_name, service, spreadsheet_id)
    #取这一列最后一行的值，其实下面的也可以封装成一个函数
    ranges = [
        f"{sub_sheet_name}!{col}{last_row}"
        for col in signal_columns
    ]

    result = service.spreadsheets().values().batchGet(
        spreadsheetId=spreadsheet_id,
        ranges=ranges
    ).execute()

    signals = []

    for value_range in result.get("valueRanges", []):
        values = value_range.get("values", [])
        signals.append(values[0][0] if values else None)

    return signals
