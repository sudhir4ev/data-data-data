from dagster import Definitions, asset, job, op


@asset
def noop_asset() -> str:
    return "dagster-ready"


@op
def log_startup_op(context) -> None:
    context.log.info("Dagster job executed successfully.")


@job
def startup_job():
    log_startup_op()


defs = Definitions(assets=[noop_asset], jobs=[startup_job])
