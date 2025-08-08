import json
from pathlib import Path
from cosmos import DbtDag, ProjectConfig, ExecutionConfig
from cosmos.config import ProfileConfig
from datetime import datetime

CONFIG_FILE = Path("/usr/local/airflow/include/dbt_dag_config.json")
jaffle_shop_path = Path("/usr/local/airflow/dbt/jaffle_shop")
dbt_executable = Path("/home/astro/dbt_venv/bin/dbt")

venv_execution_config = ExecutionConfig(
    dbt_executable_path=str(dbt_executable),
)

def load_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

dag_configs = load_config()["projects"]

for cfg in dag_configs:
    dag_id = cfg["dag_id"]

    project_config = ProjectConfig(
        dbt_project_path=Path(cfg["dbt_project_path"])
    )

    profile_config = ProfileConfig(
        profile_name=cfg["profile_name"],
        target_name=cfg["target_name"],
        profiles_yml_filepath=Path(cfg["profiles_yml_path"])
    )

    execution_config = ExecutionConfig(dbt_executable_path="dbt")

    globals()[dag_id] = DbtDag(
        dag_id=dag_id,
        project_config=ProjectConfig(jaffle_shop_path),
        profile_config=profile_config,
        execution_config=venv_execution_config,
        schedule=cfg["schedule"],
        start_date=datetime(2023, 1, 1),
        catchup=False,
        tags=["dbt", "auto"]
    )
