"""
Script para agregar rutinas Ranger (Functional Training)
Ejecutar con: python add_ranger_routines.py
"""

from database import engine
from models import Rutina, Ejercicio
from sqlmodel import Session
from scripts.data.exercises_catalog import get_description

def add_ranger_routines():
    with Session(engine) as session:
        print("🎮 Creando rutinas Ranger (Functional Training)...")
        
        # ===== RANGER PRINCIPIANTE (3 días) =====
        ranger_prin = Rutina(
            nombre="Ranger - Functional Training",
            descripcion="Entrenamiento funcional que mejora movimientos cotidianos, equilibrio, estabilidad y fuerza del core.",
            es_plantilla=True,
            nivel="principiante"
        )
        session.add(ranger_prin)
        session.commit()
        session.refresh(ranger_prin)
        
        # Ejercicios Ranger Principiante
        ejercicios_ranger_prin = [
            # Día 1 (Lunes)
            Ejercicio(nombre="Kettlebell Swing", descripcion=get_description("Kettlebell Swing"), dia_semana="Lunes", series=4, repeticiones=15, rutina_id=ranger_prin.id),
            Ejercicio(nombre="Step-ups", descripcion=get_description("Step-ups"), dia_semana="Lunes", series=3, repeticiones=12, nota="por pierna", rutina_id=ranger_prin.id),
            Ejercicio(nombre="TRX Row", descripcion=get_description("TRX Row"), dia_semana="Lunes", series=3, repeticiones=10, rutina_id=ranger_prin.id),
            Ejercicio(nombre="Russian Twist", descripcion=get_description("Russian Twist"), dia_semana="Lunes", series=3, repeticiones=15, rutina_id=ranger_prin.id),
            
            # Día 2 (Miércoles)
            Ejercicio(nombre="Medicine Ball Slam", descripcion=get_description("Medicine Ball Slam"), dia_semana="Miércoles", series=4, repeticiones=12, rutina_id=ranger_prin.id),
            Ejercicio(nombre="Lunges con rotación", descripcion=get_description("Lunges con rotación"), dia_semana="Miércoles", series=3, repeticiones=12, nota="por pierna", rutina_id=ranger_prin.id),
            Ejercicio(nombre="Push-ups con apoyo", descripcion=get_description("Push-ups con apoyo"), dia_semana="Miércoles", series=3, repeticiones=12, rutina_id=ranger_prin.id),
            Ejercicio(nombre="Plancha lateral", descripcion=get_description("Plancha lateral"), dia_semana="Miércoles", series=3, repeticiones=30, nota="30 seg por lado", rutina_id=ranger_prin.id),
            
            # Día 3 (Viernes)
            Ejercicio(nombre="Battle Ropes", descripcion=get_description("Battle Ropes"), dia_semana="Viernes", series=4, repeticiones=30, nota="30 segundos", rutina_id=ranger_prin.id),
            Ejercicio(nombre="Squat to Press", descripcion=get_description("Squat to Press"), dia_semana="Viernes", series=3, repeticiones=12, rutina_id=ranger_prin.id),
            Ejercicio(nombre="Pull-ups asistidas", descripcion=get_description("Pull-ups asistidas"), dia_semana="Viernes", series=3, repeticiones=8, rutina_id=ranger_prin.id),
            Ejercicio(nombre="Hollow Hold", descripcion=get_description("Hollow Hold"), dia_semana="Viernes", series=3, repeticiones=30, nota="30 segundos", rutina_id=ranger_prin.id),
        ]
        
        for ej in ejercicios_ranger_prin:
            session.add(ej)
        
        # ===== RANGER AVANZADO (5 días) =====
        ranger_adv = Rutina(
            nombre="Ranger - Functional Training Pro",
            descripcion="Entrenamiento funcional avanzado que mejora movimientos cotidianos, equilibrio, estabilidad y fuerza del core.",
            es_plantilla=True,
            nivel="avanzado"
        )
        session.add(ranger_adv)
        session.commit()
        session.refresh(ranger_adv)
        
        # Ejercicios Ranger Avanzado
        ejercicios_ranger_adv = [
            # Lunes (Pierna/Core)
            Ejercicio(nombre="Kettlebell Swing", descripcion=get_description("Kettlebell Swing"), dia_semana="Lunes", series=4, repeticiones=15, rutina_id=ranger_adv.id),
            Ejercicio(nombre="Step-ups", descripcion=get_description("Step-ups"), dia_semana="Lunes", series=3, repeticiones=12, rutina_id=ranger_adv.id),
            
            # Martes (Pecho/Espalda)
            Ejercicio(nombre="TRX Row", descripcion=get_description("TRX Row"), dia_semana="Martes", series=3, repeticiones=10, rutina_id=ranger_adv.id),
            Ejercicio(nombre="Push-ups", descripcion=get_description("Push-ups"), dia_semana="Martes", series=3, repeticiones=12, rutina_id=ranger_adv.id),
            
            # Miércoles (Core/HIIT)
            Ejercicio(nombre="Russian Twist", descripcion=get_description("Russian Twist"), dia_semana="Miércoles", series=3, repeticiones=15, rutina_id=ranger_adv.id),
            Ejercicio(nombre="Battle Ropes", descripcion=get_description("Battle Ropes"), dia_semana="Miércoles", series=4, repeticiones=30, nota="30 segundos", rutina_id=ranger_adv.id),
            
            # Jueves (Full Body)
            Ejercicio(nombre="Squat to Press", descripcion=get_description("Squat to Press"), dia_semana="Jueves", series=3, repeticiones=12, rutina_id=ranger_adv.id),
            Ejercicio(nombre="Lunges con rotación", descripcion=get_description("Lunges con rotación"), dia_semana="Jueves", series=3, repeticiones=12, rutina_id=ranger_adv.id),
            
            # Viernes (Espalda/Core)
            Ejercicio(nombre="Pull-ups asistidas", descripcion=get_description("Pull-ups asistidas"), dia_semana="Viernes", series=3, repeticiones=8, rutina_id=ranger_adv.id),
            Ejercicio(nombre="Hollow Hold", descripcion=get_description("Hollow Hold"), dia_semana="Viernes", series=3, repeticiones=30, nota="30 segundos", rutina_id=ranger_adv.id),
        ]
        
        for ej in ejercicios_ranger_adv:
            session.add(ej)
        
        session.commit()
        print("✅ Rutinas Ranger creadas exitosamente!")
        print(f"   - {ranger_prin.nombre} ({ranger_prin.nivel}) - 3 días")
        print(f"   - {ranger_adv.nombre} ({ranger_adv.nivel}) - 5 días")

if __name__ == "__main__":
    add_ranger_routines()
