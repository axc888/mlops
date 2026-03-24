from airflow import DAG
from airflow.operators.python import PythonOperator
import kfp

def trigger_kubeflow():
    client = kfp.Client(host="http://kubeflow-pipelines-api")

    client.create_run_from_pipeline_package(
        pipeline_file="california_housing_pipeline.yaml",
    )

with DAG("ml_pipeline", schedule_interval="@daily") as dag:
    run_kfp = PythonOperator(
        task_id="trigger_kubeflow_pipeline",
        python_callable=trigger_kubeflow
    )