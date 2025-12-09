"""
Seed de ejercicios globales
Generado automáticamente para restaurar/inicializar el catálogo de ejercicios
"""
from database import engine
from models import Ejercicio
from sqlmodel import Session, select

def seed_global_exercises():
    with Session(engine) as session:
        print("🏋️‍♂️ Verificando ejercicios globales...")
        
        # Obtener nombres de ejercicios globales existentes para evitar duplicados
        # Solo verificamos por nombre en el scope global (rutina_id IS NULL)
        existing_stmt = select(Ejercicio.nombre).where(Ejercicio.rutina_id == None)
        existing_names = set(session.exec(existing_stmt).all())
        
from scripts.data.exercises_catalog import EXERCISE_CATALOG

def seed_global_exercises():
    with Session(engine) as session:
        print("🏋️‍♂️ Verificando ejercicios globales...")
        
        # Obtener nombres de ejercicios globales existentes para evitar duplicados
        existing_stmt = select(Ejercicio.nombre).where(Ejercicio.rutina_id == None)
        existing_names = set(session.exec(existing_stmt).all())
        
        # Generar lista de ejercicios desde el catálogo
        ejercicios_data = []
        for nombre, descripcion in EXERCISE_CATALOG.items():
            # Pero para seguridad global, agregamos todo lo que esté en el catálogo principal
            ejercicios_data.append(
                Ejercicio(
                    nombre=nombre, 
                    descripcion=descripcion, 
                    series=None, 
                    repeticiones=None, 
                    peso=None, 
                    nota=None,
                    es_predeterminado=True
                )
            )
        
        count = 0
        for ej in ejercicios_data:
            if ej.nombre not in existing_names:
                session.add(ej)
                existing_names.add(ej.nombre) # Agregar al set para prevenir duplicados en la misma iteración
                count += 1
                
        session.commit()
        
        if count > 0:
            print(f"✅ Se han agregado {count} nuevos ejercicios globales.")
        else:
            print("✓ No hay nuevos ejercicios para agregar.")

if __name__ == "__main__":
    seed_global_exercises()
