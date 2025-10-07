Glue + Redshift Local (Simulación con Docker)

Este proyecto permite simular un entorno AWS Glue y Redshift en tu máquina local usando Docker y Spark con JupyterLab.
La base de datos Redshift se emula con un contenedor de Postgres

⚙️ Estructura del proyecto
├── docker-compose.yml   # Orquestación de contenedores
├── Dockerfile           # Imagen custom Spark + Jupyter
├── jobs/                # Scripts PySpark
├── data/                # CSVs de entrada
├── jars/                # Drivers JDBC
└── notebook/            # Notebooks de prueba

🔧 Servicios levantados

redshift_sim → Contenedor Postgres que simula Redshift en localhost:5439

glue_spark → Contenedor con Spark + JupyterLab (localhost:8888)

Acceso a JupyterLab

Ir al navegador:

http://127.0.0.1:8888/lab

Acceso a Postgres (Redshift Simulado)

Conectarse con un cliente SQL (ej: psql, DBeaver) usando:

host: localhost
port: 5439
db: mydb
user: admin
password: admin

📥 Descargar driver JDBC

Dentro de la carpeta jars/:

curl -o jars/postgresql-42.7.4.jar https://jdbc.postgresql.org/download/postgresql-42.7.4.jar


Este driver es necesario para que Spark pueda escribir en Postgres (simulando Redshift).