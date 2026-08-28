from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime, timedelta

# Default arguments
default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "start_date": datetime(2026, 8, 28),
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

# Define the DAG
dag = DAG(
    "dbt_snowflake_pipeline",
    default_args=default_args,
    description="Run dbt models using dbt Core",
    schedule="@daily",
    catchup=False,
)

# Path to your dbt project
DBT_PROJECT_DIR = "/mnt/c/Users/sh/Documents/snowflake_data_project"

# Task 1: Run dbt models
dbt_run = BashOperator(
    task_id="dbt_run",
    bash_command=f'cd {DBT_PROJECT_DIR} && /mnt/c/Users/sh/Documents/postgres_dbt_project/dbt-env/Scripts/dbt.exe run',
    dag=dag,
)

# Task 2: Run dbt tests
dbt_test = BashOperator(
    task_id="dbt_test",
    bash_command=f'cd {DBT_PROJECT_DIR} && /mnt/c/Users/sh/Documents/postgres_dbt_project/dbt-env/Scripts/dbt.exe test',
    dag=dag,
)

# Task dependency
dbt_run >> dbt_test