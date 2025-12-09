import sys
import os

# Agregar directorio padre al path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlmodel import Session, select
from database import engine, create_db_and_tables
from models.usuario import Usuario
from auth import get_password_hash

def create_admin_user():
    # Asegurar que las tablas existan
    create_db_and_tables()
    
    with Session(engine) as session:
        # Verificar si existe
        statement = select(Usuario).where(Usuario.username == "admin")
        user = session.exec(statement).first()
        
        if user:
            print("El usuario 'admin' ya existe.")
            return

        username = input("Ingrese nombre de usuario (default: admin): ") or "admin"
        password = input("Ingrese contraseña (default: admin): ") or "admin"
        
        hashed_password = get_password_hash(password)
        new_user = Usuario(username=username, hashed_password=hashed_password, role="admin")
        
        session.add(new_user)
        session.commit()
        print(f"✅ Usuario '{username}' creado exitosamente.")

if __name__ == "__main__":
    create_admin_user()
