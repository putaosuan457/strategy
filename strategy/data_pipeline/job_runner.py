from market.core import get_run_date,get_today_close
from data_pipeline.config import JOBS
from data_pipeline.core import get_last_row_num,get_sheet_id,update_supsheet


def run_job(job, service):
    symbols = job["symbols"]
    sheet_name = job["sheet_name"]
    
    # 1. 拉数据
    data_map = fetch_prices(symbols)
    if not data_map: return print(f"{sheet_name} 获取数据失败")
    # 3. 更新表格
    update_price_sheet(job, data_map, service)
    update_calculation(job, service)
    result = f"{sheet_name} succeed"
    print(result)
    return result

def fetch_prices(symbols: list[str]) -> dict:
    """
    批量获取多个标的的收盘价
    :param symbols: 标的列表
    :return: {symbol: price}
    """
    data_map = {}
    for symbol in symbols:
        price = get_today_close(symbol)
        data_map[symbol] = price
    return data_map

def update_price_sheet(job, data_map, service):
    spreadsheet_id = job["spreadsheet_id"]
    PRICE_SHEET = "Price_Data"

    # ✅ 时间（纽约时间）
    today_ny_str = get_run_date().strftime("%Y/%m/%d")

    # ✅ datamap → 固定顺序
    symbols = job["symbols"]
    values = [today_ny_str] + [data_map[s] for s in symbols]

    body = {"values": [values]}

    # ✅ 只做 append（核心）
    service.spreadsheets().values().append(
        spreadsheetId=spreadsheet_id,
        range=f"{PRICE_SHEET}!A:Z",
        valueInputOption="RAW",
        insertDataOption="INSERT_ROWS",
        body=body
    ).execute()

def update_calculation(job, service):
    # 1. 获取该配置组的配置信息
    spreadsheet_id = job["spreadsheet_id"]
    calculation_sheets = job.get("calculation", [])

    # 2. 循环处理每个需要计算的 sheet
    for sub_sheet in calculation_sheets:
        row_num = get_last_row_num(sub_sheet, service, spreadsheet_id)
        sheet_id = get_sheet_id(service, spreadsheet_id, sub_sheet)
        update_supsheet(service, spreadsheet_id, sheet_id, row_num)

            

