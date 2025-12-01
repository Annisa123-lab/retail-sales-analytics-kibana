from airflow.models import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.postgres.operators.postgres import PostgresOperator
from airflow.utils.task_group import TaskGroup
from datetime import datetime, timedelta
import psycopg2
import pandas as pd
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

# ==========================
# KONFIGURASI
# ==========================
DB_CONFIG = {
    "host": "localhost",
    "port": "5434",
    "database": "airflow",
    "user": "airflow",
    "password": "airflow"
}

CLEAN_CSV_PATH = "/opt/airflow/dags/P2M3_annisa_herliansyah_data_clean.csv"
ELASTICSEARCH_HOST = "http://localhost:9200"

# ==========================
# FUNCTIONS
# ==========================
def fetch_from_postgresql():
    """Ambil data dari PostgreSQL"""
    conn = None
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        query = "SELECT * FROM table_m3;"
        df = pd.read_sql_query(query, conn)
        df.to_csv("/opt/airflow/dags/P2M3_annisa_herliansyah_data_raw.csv", index=False)
        print("Data berhasil di-fetch dari PostgreSQL.")
    except Exception as e:
        print("Error:", e)
        raise
    finally:
        if conn:
            conn.close()

def data_cleaning():
    """Bersihkan data dan simpan CSV clean"""
    df = pd.read_csv("/opt/airflow/dags/P2M3_annisa_herliansyah_data_raw.csv")

    # Hapus duplikat
    df = df.drop_duplicates()

    # Normalisasi kolom
    df.columns = (
        df.columns.str.lower()
                  .str.strip()
                  .str.replace(' ', '_')
                  .str.replace(r'[^a-z0-9_]', '', regex=True)
    )

    # Handling missing values
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].fillna('Unknown')
        else:
            df[col] = df[col].fillna(0)

    df.to_csv(CLEAN_CSV_PATH, index=False)
    print("Data clean berhasil disimpan ke CSV.")

def post_to_elasticsearch():
    """Posting data ke Elasticsearch"""
    df = pd.read_csv(CLEAN_CSV_PATH)
    es = Elasticsearch([ELASTICSEARCH_HOST])

    actions = [{"_index": "data_cleaned", "_source": row.to_dict()} for _, row in df.iterrows()]
    if actions:
        bulk(es, actions)
        print(f"{len(actions)} record berhasil dipost ke Elasticsearch.")
    else:
        print("Tidak ada data untuk dipost ke Elasticsearch.")

# ==========================
# DEFAULT ARGS DAG
# ==========================
default_args = {
    'owner': 'annisa',
    'start_date': datetime(2024, 11, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=1)
}

# ==========================
# DAG DEFINITION
# ==========================
with DAG(
    "H8_m3_pipeline",
    description='H8 End-to-end CSV to Elasticsearch pipeline',
    schedule_interval='10,20,30 9 * * 6',  # Sabtu pukul 09:10, 09:20, 09:30
    default_args=default_args,
    catchup=False
) as dag:

    # TaskGroup 1: Create table (optional)
    with TaskGroup('creating_storage_structures') as creating_storage_structures:
        create_table_postgres = PostgresOperator(
            task_id="create_table_postgres",
            postgres_conn_id='postgres_default',
            sql='sql/create_table_m3.sql'
        )

    # Task 2: Fetch data
    fetching_data = PythonOperator(
        task_id='fetching_data',
        python_callable=fetch_from_postgresql
    )

    # TaskGroup 3: Data preparation
    with TaskGroup('preparing_data') as preparing_data:
        cleaning_data_task = PythonOperator(
            task_id='cleaning_data',
            python_callable=data_cleaning
        )

    # Task 4: Post to Elasticsearch
    posting_to_elasticsearch = PythonOperator(
        task_id='posting_to_elasticsearch',
        python_callable=post_to_elasticsearch
    )

# ==========================
# TASK DEPENDENCY
# ==========================
creating_storage_structures >> fetching_data >> preparing_data >> posting_to_elasticsearch
