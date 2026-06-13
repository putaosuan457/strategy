from market.core import should_run_today
from data_pipeline.config import JOBS
from data_pipeline.job_runner import run_job
from market.core import init_sheets_service

def main():
    if not should_run_today():
        print("[EXIT] Not time to run job, skipping execution")
        return
    #建立连接    
    service = init_sheets_service()
    errors = []
    for job in JOBS.values():
        try:
            run_job(job, service)
        except Exception as e:
            errors.append(
                f"daily job error: {job['sheet_name']} - {e}"
            )

    if errors:
        for err in errors:
            print(err)
        raise Exception("Some jobs failed")

if __name__ == "__main__":
    main()