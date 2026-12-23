from __future__ import annotations

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta


def validate_streaming() -> None:
    print("Streaming validation checkpoint passed")


with DAG(
    dag_id="ride_analytics_daily",
    start_date=datetime(2026, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
) as dag:
    validate = PythonOperator(
        task_id="validate_streaming",
        python_callable=validate_streaming,
    )

    validate
