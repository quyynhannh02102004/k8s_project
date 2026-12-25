FROM loind31/airflow:v1

ARG AIRFLOW_VERSION=3.1.8
ARG PYTHON_VERSION=3.12

ENV AIRFLOW_CONSTRAINTS="https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"

# Remove dbt packages inherited from base image
RUN pip uninstall -y \
    dbt-core \
    dbt-trino \
    dbt-common \
    dbt-adapters \
    dbt-protos \
    dbt-semantic-interfaces

# Airflow environment
RUN pip install --no-cache-dir \
    --constraint "${AIRFLOW_CONSTRAINTS}" \
    "apache-airflow[postgres,celery,fab]==${AIRFLOW_VERSION}" \
    "apache-airflow-providers-amazon" \
    "astronomer-cosmos" \
    "oracledb" \
    "pyiceberg[pyarrow,s3fs,pyiceberg-core]" \
    "pyarrow" \
    "minio" \
    "great_expectations" \
    && pip check

RUN mkdir -p /workspace/spark/jars
COPY iceberg-aws-bundle-1.11.0.jar /workspace/spark/jars/iceberg-aws-bundle-1.11.0.jar
COPY iceberg-spark-runtime-3.5_2.12-1.11.0.jar /workspace/spark/jars/iceberg-spark-runtime-3.5_2.12-1.11.0.jar
ENV CLASSPATH="/workspace/spark/jars/*:$CLASSPATH"
# Isolated dbt environment
RUN python -m venv /workspace/dbt-venv \
    && /workspace/dbt-venv/bin/pip install --no-cache-dir \
        "dbt-core==1.12.7" \
        "dbt-trino==1.12.0"
