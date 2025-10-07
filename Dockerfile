FROM openjdk:11-jdk-slim

# Versión Spark compatible con Glue 4
ENV SPARK_VERSION=3.3.1
ENV HADOOP_VERSION=3

# Instalar dependencias
RUN apt-get update && apt-get install -y \
    python3 python3-pip wget curl \
    && rm -rf /var/lib/apt/lists/*

# Descargar Spark desde archive.apache.org
RUN wget https://archive.apache.org/dist/spark/spark-${SPARK_VERSION}/spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION}.tgz \
    && tar xvf spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION}.tgz \
    && mv spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION} /opt/spark \
    && rm spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION}.tgz

# Variables de entorno
ENV SPARK_HOME=/opt/spark
ENV PATH=$SPARK_HOME/bin:$PATH

# Instalar PySpark y Jupyter
RUN pip3 install pyspark==${SPARK_VERSION} jupyter
