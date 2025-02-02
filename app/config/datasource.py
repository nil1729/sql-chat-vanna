import os

postgres_config = {
    "host": str(os.getenv("POSTGRES_HOST", "localhost")),
    "port": int(os.getenv("POSTGRES_PORT", "5432")),
    "user": str(os.getenv("POSTGRES_USER", "postgres")),
    "password": str(os.getenv("POSTGRES_PASSWORD", None)),
    "database": str(os.getenv("POSTGRES_DATABASE", "postgres")),
}

trino_config = {
    "host": str(os.getenv("TRINO_HOST", "localhost")),
    "port": int(os.getenv("TRINO_PORT", "8080")),
    "user": str(os.getenv("TRINO_USER", "admin")),
    "password": str(os.getenv("TRINO_PASSWORD", None)),
    "database": str(os.getenv("TRINO_CATALOG", "iceberg")),
}
