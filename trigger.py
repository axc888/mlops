from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import kfp

def trigger_kubeflow():
    client = kfp.Client(host="http://kubeflow-pipelines-api")

    run = client.create_run_from_pipeline_package(
        pipeline_file="california_housing_pipeline.yaml",
        experiment_name="mlops-pipeline",
        run_name="daily-run"
    )

    print("Pipeline triggered:", run)

with DAG(
    "ml_pipeline",
    schedule_interval="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False
) as dag:

    run_kfp = PythonOperator(
        task_id="trigger_kubeflow_pipeline",
        python_callable=trigger_kubeflow
    )
