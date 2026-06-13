
from signal_monitor.config import JOBS
from signal_monitor.core import get_signals
from signal_monitor.auto_email import send_email_GLD_GDX_weekly

def run_job_weekly(job, service):
    if not job.get("weekly_signal_columns"):
        print(f"skip weekly job: {job['sheet_name']} (no weekly_signal_columns)")
        return
    sheet_name = job["sheet_name"]
    frequency = "weekly"
    
    signals = get_signals(service,job,frequency)

     # 根据 sheet_name 找函数
    func = SHEET_FUNCTIONS_weekly.get(sheet_name)

    if func:
        func(signals)
    else:
        print(f"未定义处理函数: {sheet_name}")

    return 





def process_type_GLD_GDX(signals):
    trade_date,close_price,ma_20w, std_dev = signals
    
    close_price = float(close_price)
    ma_20w = float(ma_20w)
    std_dev = float(std_dev)

    print(f"trade_date: {trade_date}")
    print(f"close_price: {close_price}")
    print(f"ma_20w: {ma_20w}")
    print(f"std_dev: {std_dev}")
    
    send_email_GLD_GDX_weekly(trade_date,close_price,ma_20w, std_dev)

SHEET_FUNCTIONS_weekly = {
    "GLD_GDX": process_type_GLD_GDX,
}
            

