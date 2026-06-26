from core.karim_service import run_karim_pipeline


def run_investigation(environment: str):

    dataset = run_karim_pipeline()

    return {
        "status": "success",
        "environment": environment,
        "dataset": dataset
    }