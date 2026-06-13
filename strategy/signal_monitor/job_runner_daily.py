
from signal_monitor.config import JOBS
from signal_monitor.core import get_signals
from signal_monitor.auto_email import send_email_GLD_GDX_daily,send_email_SLV_SIL_daily

def run_job_daily(job, service):
    if not job.get("daily_signal_columns"):
        print(f"skip daily job: {job['sheet_name']} (no daily_signal_columns)")
        return
    sheet_name = job["sheet_name"]
    frequency = "daily"
    
    signals = get_signals(service,job,frequency)

     # 根据 sheet_name 找函数
    func = SHEET_FUNCTIONS.get(sheet_name)

    if func:
        func(signals)
    else:
        print(f"未定义处理函数: {sheet_name}")

    return 




#可修改计算逻辑
def process_type_GLD_GDX(signals):
    trade_date,residual, cum_residual, cum_residual_days = signals
    
    residual = float(residual.replace("%", "")) / 100
    cum_residual = float(cum_residual.replace("%", "")) / 100
    cum_residual_days = int(cum_residual_days)
    print(f"trade_date: {trade_date}")
    print(f"residual: {residual}")
    print(f"cum_residual: {cum_residual}")
    print(f"cum_residual_days: {cum_residual_days}")
    
    if abs(cum_residual) > 0.05:
        send_email_GLD_GDX_daily(trade_date,residual,cum_residual,cum_residual_days)

def process_type_SLV_SIL(signals):
    trade_date,residual, cum_residual, cum_residual_days = signals
    
    residual = float(residual.replace("%", "")) / 100
    cum_residual = float(cum_residual.replace("%", "")) / 100
    cum_residual_days = int(cum_residual_days)
    print(f"trade_date: {trade_date}")
    print(f"residual: {residual}")
    print(f"cum_residual: {cum_residual}")
    print(f"cum_residual_days: {cum_residual_days}")
    
    if abs(cum_residual) > 0.05:
        send_email_SLV_SIL_daily(trade_date,residual,cum_residual,cum_residual_days)

#随着计算个数的增加而增加
SHEET_FUNCTIONS = {
    "GLD_GDX": process_type_GLD_GDX,
    "SLV_SIL": process_type_SLV_SIL,
}
            

