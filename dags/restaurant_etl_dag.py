from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

from scripts.etl import PROCESSED_PATH, run_etl
from scripts.load_mysql import load_to_mysql

default_args = {
    "owner": "yehia",
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="restaurant_etl_pipeline",
    description="Extract & clean Zomato CSV, then load into MySQL",
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["restaurant-explorer", "etl"],
) as dag:

    extract_and_transform_task = PythonOperator(
        task_id="extract_and_transform_csv",
        python_callable=run_etl,
    )

    load_to_mysql_task = PythonOperator(
        task_id="load_cleaned_data_to_mysql",
        python_callable=load_to_mysql,
        op_kwargs={"csv_path": PROCESSED_PATH},
    )

    extract_and_transform_task >> load_to_mysql_task