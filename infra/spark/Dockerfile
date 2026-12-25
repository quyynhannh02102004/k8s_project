FROM loind31/spark:v0

RUN pip install great-expectations --no-cache-dir
COPY ./jupyter/iceberg-aws-bundle-1.11.0.jar /workspace/spark/jars/iceberg-aws-bundle-1.11.0.jar
COPY ./jupyter/iceberg-spark-runtime-3.5_2.12-1.11.0.jar /workspace/spark/jars/iceberg-spark-runtime-3.5_2.12-1.11.0.jar