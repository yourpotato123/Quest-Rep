import sys
import os

from models.rutinas import Rutina
from models.ejercicios import Ejercicio
from database import create_db_and_tables

print(">>> Ejecutando create_tables.py")

def main():
    print(">>> Creando tablas en la base de datos…")
    create_db_and_tables()
    print(">>> Tablas creadas correctamente.")


if __name__ == "__main__":
    main()
