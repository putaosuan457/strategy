from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import pandas_market_calendars as mcal
import pandas as pd
from yahooquery import Ticker
import yfinance as yf
from yahooquery import Ticker
from googleapiclient.discovery import build
from google.auth import default

_run_time = None

def get_run_time():
    global _run_time
    if _run_time is None:
        ny_tz = ZoneInfo("America/New_York")
        _run_time = datetime.now(ny_tz)
        #_run_time = datetime(2026, 3, 13, 14, 30, tzinfo=ny_tz)  # 🔥 调试用
    return _run_time

def get_run_date():
    return get_run_time().date()

import pandas_market_calendars as mcal


def should_run_today() -> bool:
    #判断今天是否应该运行（基于美国纽约交易日）
    now = get_run_time()

    # 获取 NYSE 日历
    nyse = mcal.get_calendar("NYSE")
    today_str = now.strftime("%Y-%m-%d")

    # 查询今天是否为交易日
    schedule = nyse.schedule(start_date=today_str, end_date=today_str)

    if schedule.empty:
        print("[EXIT] no trade days")
        return False  # 休市（周末/节假日）
    return True

def should_run_weekly() -> bool:
    """判断今日（纽约时间）是否为周五"""
    # weekday() 返回 0~6（周一到周日），4 代表周五
    if get_run_date().weekday() == 4:
        print("今日为周五，执行每周数据计算")
        return True
    else:
        print("今日不为周五，跳过每周数据计算")
        return False

def init_sheets_service():
    creds, _ = default(scopes=[
        "https://www.googleapis.com/auth/spreadsheets"
    ])

    service = build("sheets", "v4", credentials=creds)

    return service

def close_sheets_service(service):
    """
    Google Sheets API 不需要显式关闭连接。
    这个函数主要是为了：
    1. 保持代码结构统一
    2. 未来扩展（比如日志 / metrics / retry统计）
    """
    pass

def get_today_close(symbol: str):
    ny_tz = ZoneInfo("America/New_York")
    today_ny = get_run_date()

    start = today_ny.strftime("%Y-%m-%d")
    end = (today_ny + timedelta(days=1)).strftime("%Y-%m-%d")

    df = Ticker(symbol).history(start=start, end=end, interval="1d").reset_index()

    if df.empty:
        return None

    if "date" not in df.columns or "close" not in df.columns:
        return None

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["close"] = pd.to_numeric(df["close"], errors="coerce")

    sub_today = df[df["date"].dt.date == today_ny]

    if sub_today.empty:
        return None

    last = sub_today.sort_values("date").iloc[-1]
    close_value = last["close"]
    
    if pd.isna(close_value):
        return None
    return float(close_value)