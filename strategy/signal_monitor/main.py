from market.core import should_run_today,should_run_weekly
from signal_monitor.config import JOBS
from signal_monitor.job_runner_daily import run_job_daily
from signal_monitor.job_runner_weekly import run_job_weekly
from market.core import init_sheets_service

def main():

    is_daily_run_day = should_run_today()
    is_weekly_run_day = should_run_weekly()

    if not (is_daily_run_day or is_weekly_run_day):
        return
    errors = []
    service = init_sheets_service()

    if is_daily_run_day:
        for job in JOBS.values():
            try:
                run_job_daily(job, service)
            except Exception as e:
                errors.append(
                    f"daily job error: {job['sheet_name']} - {e}"
                )

    if is_weekly_run_day:
        for job in JOBS.values():
            try:
                run_job_weekly(job, service)
            except Exception as e:
                errors.append(
                    f"weekly job error: {job['sheet_name']} - {e}"
                )
    
    if errors:
        for err in errors:
            print(err)
        raise Exception("Some jobs failed")

if __name__ == "__main__":
    main()