from typing import Generator
import os
from sqlmodel import SQLModel, create_engine, Session
from dotenv import load_dotenv
import psycopg

load_dotenv()

DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "postgres")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "gymRutinas_db")


def crear_base_de_datos_si_no_existe():
    """
    Verifica si la base de datos existe. 
    Si no, la crea usando psycopg3.
    """
    try:
        print("Verificando si la base de datos existe...")

        # Conectamos a la BD por defecto "postgres"
        with psycopg.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASS,
            dbname="postgres",
        ) as conn:
            conn.autocommit = True
            with conn.cursor() as cur:
                # Verificar si la BD ya existe
                cur.execute(f"SELECT 1 FROM pg_database WHERE datname = %s", (DB_NAME,))
                existe = cur.fetchone()
                if not existe:
                    print(f"Creando base de datos '{DB_NAME}'...")
                    cur.execute(f'CREATE DATABASE "{DB_NAME}"')
                    print("Base de datos creada exitosamente")
                else:
                    print("La base de datos ya existe")

    except Exception as e:
        print(f"Error al crear la base de datos: {e}")
        print("Asegúrate de que PostgreSQL esté corriendo y las credenciales sean correctas")


# Llamamos a la función para crear la base de datos si no existe
crear_base_de_datos_si_no_existe()

# URL para SQLAlchemy / SQLModel usando psycopg3
DATABASE_URL = f"postgresql+psycopg://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

print("=" * 50)
print("DATABASE_URL a usar:")
print(DATABASE_URL)
print("=" * 50)

# Crear engine
engine = create_engine(DATABASE_URL, echo=True)

# Función para crear todas las tablas definidas en los modelos
def create_db_and_tables():
    print(">>> Creando tablas si no existen...")
    SQLModel.metadata.create_all(engine)
    print(">>> Tablas creadas.")

# Generador de sesiones
def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
