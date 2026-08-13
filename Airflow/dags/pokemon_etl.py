import sys
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

sys.path.append("/opt/etl")
from src.pipeline import pipeline

with DAG(
    dag_id="pokemon_etl",
    start_date=datetime(2026,8,3),
    schedule="@daily",
    catchup= False,
) as dag:
    run_pipeline = PythonOperator(task_id="run_pipeline",python_callable=pipeline, )