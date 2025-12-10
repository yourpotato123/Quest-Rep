"""
Script para agregar rutinas Pícaro (CrossFit)
Ejecutar con: python add_picaro_routines.py
"""

from database import engine
from models import Rutina, Ejercicio
from sqlmodel import Session
from scripts.data.exercises_catalog import get_description

def add_picaro_routines():
    with Session(engine) as session:
        print("🎮 Creando rutinas Pícaro (CrossFit)...")
        
        # ===== PÍCARO PRINCIPIANTE (3 días) =====
        picaro_prin = Rutina(
            nombre="Pícaro - CrossFit",
            descripcion="Rutinas variadas que combinan fuerza, cardio y gimnasia funcional. Busca mejorar rendimiento general y condición física.",
            es_plantilla=True,
            nivel="principiante"
        )
        session.add(picaro_prin)
        session.commit()
        session.refresh(picaro_prin)
        
        # Ejercicios Pícaro Principiante
        ejercicios_picaro_prin = [
            # Día 1 (Lunes)
            Ejercicio(nombre="Clean and Jerk", descripcion=get_description("Clean and Jerk"), dia_semana="Lunes", series=4, repeticiones=5, rutina_id=picaro_prin.id),
            Ejercicio(nombre="Pull-ups", descripcion=get_description("Pull-ups"), dia_semana="Lunes", series=4, repeticiones=8, rutina_id=picaro_prin.id),
            Ejercicio(nombre="Box Jumps", descripcion=get_description("Box Jumps"), dia_semana="Lunes", series=3, repeticiones=12, rutina_id=picaro_prin.id),
            Ejercicio(nombre="Sit-ups", descripcion=get_description("Sit-ups"), dia_semana="Lunes", series=3, repeticiones=15, rutina_id=picaro_prin.id),
            
            # Día 2 (Miércoles)
            Ejercicio(nombre="Thrusters", descripcion=get_description("Thrusters"), dia_semana="Miércoles", series=4, repeticiones=8, rutina_id=picaro_prin.id),
            Ejercicio(nombre="Kettlebell swings", descripcion=get_description("Kettlebell swings"), dia_semana="Miércoles", series=3, repeticiones=15, rutina_id=picaro_prin.id),
            Ejercicio(nombre="Burpees", descripcion=get_description("Burpees"), dia_semana="Miércoles", series=4, repeticiones=12, rutina_id=picaro_prin.id),
            Ejercicio(nombre="Plank", descripcion=get_description("Plank"), dia_semana="Miércoles", series=3, repeticiones=1, nota="1 minuto", rutina_id=picaro_prin.id),
            
            # Día 3 (Viernes)
            Ejercicio(nombre="Deadlift", descripcion=get_description("Deadlift"), dia_semana="Viernes", series=4, repeticiones=6, rutina_id=picaro_prin.id),
            Ejercicio(nombre="Push-ups", descripcion=get_description("Push-ups"), dia_semana="Viernes", series=4, repeticiones=12, rutina_id=picaro_prin.id),
            Ejercicio(nombre="Rowing machine", descripcion=get_description("Rowing machine"), dia_semana="Viernes", series=1, repeticiones=10, nota="10 minutos", rutina_id=picaro_prin.id),
            Ejercicio(nombre="Hanging knee raises", descripcion=get_description("Hanging knee raises"), dia_semana="Viernes", series=3, repeticiones=12, rutina_id=picaro_prin.id),
        ]
        
        for ej in ejercicios_picaro_prin:
            session.add(ej)
        
        # ===== PÍCARO AVANZADO (5 días) =====
        picaro_adv = Rutina(
            nombre="Pícaro - CrossFit Pro",
            descripcion="Rutinas variadas avanzadas que combinan fuerza, cardio y gimnasia funcional. Busca mejorar rendimiento general y condición física.",
            es_plantilla=True,
            nivel="avanzado"
        )
        session.add(picaro_adv)
        session.commit()
        session.refresh(picaro_adv)
        
        # Ejercicios Pícaro Avanzado
        ejercicios_picaro_adv = [
            # Lunes (Pierna)
            Ejercicio(nombre="Back Squat", descripcion=get_description("Back Squat"), dia_semana="Lunes", series=4, repeticiones=6, rutina_id=picaro_adv.id),
            Ejercicio(nombre="Box Jumps", descripcion=get_description("Box Jumps"), dia_semana="Lunes", series=3, repeticiones=12, rutina_id=picaro_adv.id),
            
            # Martes (Pecho/Hombros)
            Ejercicio(nombre="Push Press", descripcion=get_description("Push Press"), dia_semana="Martes", series=4, repeticiones=8, rutina_id=picaro_adv.id),
            Ejercicio(nombre="Push-ups", descripcion=get_description("Push-ups"), dia_semana="Martes", series=3, repeticiones=12, rutina_id=picaro_adv.id),
            
            # Miércoles (Espalda/Core)
            Ejercicio(nombre="Deadlift", descripcion=get_description("Deadlift"), dia_semana="Miércoles", series=4, repeticiones=5, rutina_id=picaro_adv.id),
            Ejercicio(nombre="Pull-ups", descripcion=get_description("Pull-ups"), dia_semana="Miércoles", series=3, repeticiones=8, rutina_id=picaro_adv.id),
            Ejercicio(nombre="Plank", descripcion=get_description("Plank"), dia_semana="Miércoles", series=3, repeticiones=1, nota="1 minuto", rutina_id=picaro_adv.id),
            
            # Jueves (Full Body HIIT)
            Ejercicio(nombre="Thrusters", descripcion=get_description("Thrusters"), dia_semana="Jueves", series=4, repeticiones=10, rutina_id=picaro_adv.id),
            Ejercicio(nombre="Kettlebell swings", descripcion=get_description("Kettlebell swings"), dia_semana="Jueves", series=3, repeticiones=15, rutina_id=picaro_adv.id),
            Ejercicio(nombre="Burpees", descripcion=get_description("Burpees"), dia_semana="Jueves", series=3, repeticiones=12, rutina_id=picaro_adv.id),
            
            # Viernes (Core/Pierna)
            Ejercicio(nombre="Front Squat", descripcion=get_description("Front Squat"), dia_semana="Viernes", series=4, repeticiones=6, rutina_id=picaro_adv.id),
            Ejercicio(nombre="Lunges", descripcion=get_description("Lunges"), dia_semana="Viernes", series=3, repeticiones=12, nota="por pierna", rutina_id=picaro_adv.id),
            Ejercicio(nombre="Hanging knee raises", descripcion=get_description("Hanging knee raises"), dia_semana="Viernes", series=3, repeticiones=15, rutina_id=picaro_adv.id),
        ]
        
        for ej in ejercicios_picaro_adv:
            session.add(ej)
        
        session.commit()
        print("✅ Rutinas Pícaro creadas exitosamente!")
        print(f"   - {picaro_prin.nombre} ({picaro_prin.nivel}) - 3 días")
        print(f"   - {picaro_adv.nombre} ({picaro_adv.nivel}) - 5 días")

if __name__ == "__main__":
    add_picaro_routines()
