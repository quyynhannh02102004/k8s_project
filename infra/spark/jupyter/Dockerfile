FROM loind31/jupyter-spark:v0

RUN pip install great-expectations --no-cache-dir
COPY iceberg-aws-bundle-1.11.0.jar /workspace/spark/jars/iceberg-aws-bundle-1.11.0.jar
COPY iceberg-spark-runtime-3.5_2.12-1.11.0.jar /workspace/spark/jars/iceberg-spark-runtime-3.5_2.12-1.11.0.jar