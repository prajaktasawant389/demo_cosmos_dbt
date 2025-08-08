from datetime import datetime
from pathlib import Path

from cosmos import DbtDag, ProjectConfig, ExecutionConfig
from cosmos.config import ProfileConfig

jaffle_shop_path = Path("/usr/local/airflow/dbt/jaffle_shop")
dbt_executable = Path("/home/astro/dbt_venv/bin/dbt")

venv_execution_config = ExecutionConfig(
    dbt_executable_path=str(dbt_executable),
)

profile_config = ProfileConfig(
    profile_name="dbt_snowflake_profile",
    target_name="dev",
    profiles_yml_filepath=Path("/usr/local/airflow/profiles.yml")
)

simple_dag = DbtDag(
    project_config=ProjectConfig(jaffle_shop_path),
    profile_config=profile_config,
    execution_config=venv_execution_config,
    schedule="@daily",
    start_date=datetime(2023, 1, 1),
    catchup=False,
    dag_id="simple_dag",
    tags=["simple"],
)
