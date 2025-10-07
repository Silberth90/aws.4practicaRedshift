# ==========================================================
# 1. Importación de librerías
# ==========================================================
from pyspark.sql import SparkSession


# ==========================================================
# 2. Crear SparkSession con driver JDBC de Postgres (simula Redshift)
# ==========================================================
spark = SparkSession.builder \
    .appName("GlueLocalRedshiftSim") \
    .config("spark.jars", "/app/jars/postgresql-42.7.4.jar") \
    .getOrCreate()

print("Versión de Spark:", spark.version)


# ==========================================================
# 3. Configuración de conexión JDBC
# ==========================================================
jdbc_url = "jdbc:postgresql://redshift_sim:5432/mydb"   # redshift_sim = nombre del contenedor
connection_properties = {
    "user": "admin",
    "password": "admin",
    "driver": "org.postgresql.Driver"
}


# ==========================================================
# 4. Lectura del CSV en Spark
# ==========================================================
df = (
    spark.read
    .option("header", True)        # Primera fila como encabezado
    .option("inferSchema", True)   # Inferir tipos de columnas
    .csv("/app/data/pacientesBronce.csv")
)

print("Preview del DataFrame:")
df.show(5)
df.printSchema()


# ==========================================================
# 5. Escritura del DataFrame en tabla (simulación Redshift)
# ==========================================================
df.write.jdbc(
    url=jdbc_url,
    table="pacientes_redshift",
    mode="overwrite",   # "append" para insertar, "overwrite" para reemplazar
    properties=connection_properties
)

print("Datos cargados en tabla 'pacientes_redshift' en el simulador Redshift (Postgres local)")

spark.stop()
