"""
Script de migración para actualizar las descripciones de los ejercicios en las rutinas RPG existentes.
Se basa en el catálogo centralizado scripts/data/exercises_catalog.py
"""

from database import engine
from models import Rutina, Ejercicio
from sqlmodel import Session, select
from scripts.data.exercises_catalog import get_description

def update_rpg_descriptions():
    with Session(engine) as session:
        print("🔄 Actualizando descripciones de ejercicios RPG...")
        
        # Obtener todas las rutinas plantilla
        routines = session.exec(select(Rutina).where(Rutina.es_plantilla == True)).all()
        
        count_updated = 0
        
        for routine in routines:
            print(f"   Revisando rutina: {routine.nombre}...")
            # Obtener ejercicios de esta rutina
            ejercicios = session.exec(select(Ejercicio).where(Ejercicio.rutina_id == routine.id)).all()
            
            for ej in ejercicios:
                # Buscar descripción en el catálogo
                # get_description devuelve un default si no encuentra, pero queremos respetar si ya tiene descripción?
                # El usuario pidió "tengan la misma descripcion". Así que sobrescribimos.
                new_desc = get_description(ej.nombre)
                
                # Si la descripción cambió, actualizamos
                if ej.descripcion != new_desc:
                    ej.descripcion = new_desc
                    session.add(ej)
                    count_updated += 1
        
        session.commit()
        print(f"✅ Se han actualizado {count_updated} ejercicios con las nuevas descripciones del catálogo.")

if __name__ == "__main__":
    update_rpg_descriptions()
