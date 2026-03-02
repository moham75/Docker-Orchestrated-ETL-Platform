import pendulum
from datetime import timedelta
from airflow import DAG
from airflow.providers.docker.operators.docker import DockerOperator

with DAG(
    dag_id="daily_etl",
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    schedule="@daily",
    catchup=False,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(minutes=1),
    }
    ) as dag:
    
    run_etl = DockerOperator(
        task_id="run_etl_container",
        image="etl_runner:latest",
        command="python etl.py",
        docker_url="unix:///var/run/docker.sock",
        network_mode="dockerproject2_default", 
    )


    run_etl 