"""
Script para agregar rutinas Monje (Cardio + Core)
Ejecutar con: python add_monje_routines.py
"""

from database import engine
from models import Rutina, Ejercicio
from sqlmodel import Session
from scripts.data.exercises_catalog import get_description

def add_monje_routines():
    with Session(engine) as session:
        print("🎮 Creando rutinas Monje (Cardio + Core)...")
        
        # ===== MONJE PRINCIPIANTE (3 días) =====
        monje_prin = Rutina(
            nombre="Monje - Cardio + Core",
            descripcion="Enfocado en resistencia cardiovascular y fortalecimiento del core. Ideal para definición abdominal y mejora del rendimiento aeróbico.",
            es_plantilla=True,
            nivel="principiante"
        )
        session.add(monje_prin)
        session.commit()
        session.refresh(monje_prin)
        
        # Ejercicios Monje Principiante
        ejercicios_monje_prin = [
            # Día 1 (Lunes)
            Ejercicio(nombre="Mountain Climbers", descripcion=get_description("Mountain Climbers"), dia_semana="Lunes", series=4, repeticiones=30, nota="30 segundos", rutina_id=monje_prin.id),
            Ejercicio(nombre="Crunch", descripcion=get_description("Crunch"), dia_semana="Lunes", series=3, repeticiones=15, rutina_id=monje_prin.id),
            Ejercicio(nombre="Plancha", descripcion=get_description("Plancha"), dia_semana="Lunes", series=3, repeticiones=45, nota="45 segundos", rutina_id=monje_prin.id),
            
            # Día 2 (Miércoles)
            Ejercicio(nombre="Jumping Jacks", descripcion=get_description("Jumping Jacks"), dia_semana="Miércoles", series=4, repeticiones=30, nota="30 segundos", rutina_id=monje_prin.id),
            Ejercicio(nombre="Russian Twist", descripcion=get_description("Russian Twist"), dia_semana="Miércoles", series=3, repeticiones=15, rutina_id=monje_prin.id),
            Ejercicio(nombre="Hollow Hold", descripcion=get_description("Hollow Hold"), dia_semana="Miércoles", series=3, repeticiones=30, nota="30 segundos", rutina_id=monje_prin.id),
            
            # Día 3 (Viernes)
            Ejercicio(nombre="Burpees", descripcion=get_description("Burpees"), dia_semana="Viernes", series=4, repeticiones=12, rutina_id=monje_prin.id),
            Ejercicio(nombre="Leg Raises", descripcion=get_description("Leg Raises"), dia_semana="Viernes", series=3, repeticiones=12, rutina_id=monje_prin.id),
            Ejercicio(nombre="Side Plank", descripcion=get_description("Side Plank"), dia_semana="Viernes", series=3, repeticiones=30, nota="30 seg por lado", rutina_id=monje_prin.id),
        ]
        
        for ej in ejercicios_monje_prin:
            session.add(ej)
        
        # ===== MONJE AVANZADO (5 días) =====
        monje_adv = Rutina(
            nombre="Monje - Cardio + Core Pro",
            descripcion="Enfocado en resistencia cardiovascular avanzada y fortalecimiento intenso del core. Ideal para definición abdominal y máximo rendimiento aeróbico.",
            es_plantilla=True,
            nivel="avanzado"
        )
        session.add(monje_adv)
        session.commit()
        session.refresh(monje_adv)
        
        # Ejercicios Monje Avanzado
        ejercicios_monje_adv = [
            # Lunes (Core)
            Ejercicio(nombre="Mountain Climbers", descripcion=get_description("Mountain Climbers"), dia_semana="Lunes", series=4, repeticiones=30, nota="30 segundos", rutina_id=monje_adv.id),
            Ejercicio(nombre="Crunch", descripcion=get_description("Crunch"), dia_semana="Lunes", series=3, repeticiones=15, rutina_id=monje_adv.id),
            
            # Martes (Cardio)
            Ejercicio(nombre="Jumping Jacks", descripcion=get_description("Jumping Jacks"), dia_semana="Martes", series=4, repeticiones=30, nota="30 segundos", rutina_id=monje_adv.id),
            Ejercicio(nombre="Burpees", descripcion=get_description("Burpees"), dia_semana="Martes", series=3, repeticiones=12, rutina_id=monje_adv.id),
            
            # Miércoles (Core)
            Ejercicio(nombre="Russian Twist", descripcion=get_description("Russian Twist"), dia_semana="Miércoles", series=3, repeticiones=15, rutina_id=monje_adv.id),
            Ejercicio(nombre="Hollow Hold", descripcion=get_description("Hollow Hold"), dia_semana="Miércoles", series=3, repeticiones=30, nota="30 segundos", rutina_id=monje_adv.id),
            
            # Jueves (Cardio)
            Ejercicio(nombre="High Knees", descripcion=get_description("High Knees"), dia_semana="Jueves", series=4, repeticiones=30, nota="30 segundos", rutina_id=monje_adv.id),
            Ejercicio(nombre="Mountain Climbers", descripcion=get_description("Mountain Climbers"), dia_semana="Jueves", series=3, repeticiones=30, nota="30 segundos", rutina_id=monje_adv.id),
            
            # Viernes (Full Core)
            Ejercicio(nombre="Side Plank", descripcion=get_description("Side Plank"), dia_semana="Viernes", series=3, repeticiones=30, nota="30 seg por lado", rutina_id=monje_adv.id),
            Ejercicio(nombre="Leg Raises", descripcion=get_description("Leg Raises"), dia_semana="Viernes", series=3, repeticiones=12, rutina_id=monje_adv.id),
            Ejercicio(nombre="Plank", descripcion=get_description("Plank"), dia_semana="Viernes", series=3, repeticiones=45, nota="45 segundos", rutina_id=monje_adv.id),
        ]
        
        for ej in ejercicios_monje_adv:
            session.add(ej)
        
        session.commit()
        print("✅ Rutinas Monje creadas exitosamente!")
        print(f"   - {monje_prin.nombre} ({monje_prin.nivel}) - 3 días")
        print(f"   - {monje_adv.nombre} ({monje_adv.nivel}) - 5 días")

if __name__ == "__main__":
    add_monje_routines()
