"""
Script para agregar rutinas Explorador (HIIT Cardio)
Ejecutar con: python add_explorador_routines.py
"""

from database import engine
from models import Rutina, Ejercicio
from sqlmodel import Session
from scripts.data.exercises_catalog import get_description

def add_explorador_routines():
    with Session(engine) as session:
        print("🎮 Creando rutinas Explorador (HIIT Cardio)...")
        
        # ===== EXPLORADOR PRINCIPIANTE (3 días) =====
        explorador_prin = Rutina(
            nombre="Explorador - HIIT Cardio",
            descripcion="Entrenamiento interválico de alta intensidad para mejorar la resistencia cardiovascular y quemar grasa rápidamente.",
            es_plantilla=True,
            nivel="principiante"
        )
        session.add(explorador_prin)
        session.commit()
        session.refresh(explorador_prin)
        
        # Ejercicios Explorador Principiante
        ejercicios_explorador_prin = [
            # Día 1 (Lunes)
            Ejercicio(nombre="Burpees", descripcion=get_description("Burpees"), dia_semana="Lunes", series=5, repeticiones=20, nota="20 segundos", rutina_id=explorador_prin.id),
            Ejercicio(nombre="Mountain climbers", descripcion=get_description("Mountain climbers"), dia_semana="Lunes", series=5, repeticiones=30, nota="30 segundos", rutina_id=explorador_prin.id),
            Ejercicio(nombre="Saltos en cuerda", descripcion=get_description("Saltos en cuerda"), dia_semana="Lunes", series=5, repeticiones=1, nota="1 minuto", rutina_id=explorador_prin.id),
            
            # Día 2 (Miércoles)
            Ejercicio(nombre="Sprint en cinta", descripcion=get_description("Sprint en cinta"), dia_semana="Miércoles", series=10, repeticiones=20, nota="20 seg con 40 seg descanso", rutina_id=explorador_prin.id),
            Ejercicio(nombre="Jumping jacks", descripcion=get_description("Jumping jacks"), dia_semana="Miércoles", series=4, repeticiones=30, nota="30 segundos", rutina_id=explorador_prin.id),
            Ejercicio(nombre="Plancha lateral", descripcion=get_description("Plancha lateral"), dia_semana="Miércoles", series=3, repeticiones=30, nota="30 seg por lado", rutina_id=explorador_prin.id),
            
            # Día 3 (Viernes)
            Ejercicio(nombre="Kettlebell swings", descripcion=get_description("Kettlebell swings"), dia_semana="Viernes", series=4, repeticiones=15, rutina_id=explorador_prin.id),
            Ejercicio(nombre="Squat jumps", descripcion=get_description("Squat jumps"), dia_semana="Viernes", series=4, repeticiones=12, rutina_id=explorador_prin.id),
            Ejercicio(nombre="High knees", descripcion=get_description("High knees"), dia_semana="Viernes", series=4, repeticiones=30, nota="30 segundos", rutina_id=explorador_prin.id),
        ]
        
        for ej in ejercicios_explorador_prin:
            session.add(ej)
        
        # ===== EXPLORADOR AVANZADO (5 días) =====
        explorador_adv = Rutina(
            nombre="Explorador - HIIT Cardio Pro",
            descripcion="Entrenamiento interválico de alta intensidad avanzado para mejorar la resistencia cardiovascular y quemar grasa rápidamente.",
            es_plantilla=True,
            nivel="avanzado"
        )
        session.add(explorador_adv)
        session.commit()
        session.refresh(explorador_adv)
        
        # Ejercicios Explorador Avanzado
        ejercicios_explorador_adv = [
            # Lunes
            Ejercicio(nombre="Burpees", descripcion=get_description("Burpees"), dia_semana="Lunes", series=5, repeticiones=20, nota="20 segundos", rutina_id=explorador_adv.id),
            Ejercicio(nombre="Mountain climbers", descripcion=get_description("Mountain climbers"), dia_semana="Lunes", series=5, repeticiones=30, nota="30 segundos", rutina_id=explorador_adv.id),
            
            # Martes
            Ejercicio(nombre="Sprint cinta", descripcion=get_description("Sprint cinta"), dia_semana="Martes", series=10, repeticiones=20, nota="20 seg con 40 seg descanso", rutina_id=explorador_adv.id),
            Ejercicio(nombre="Jumping jacks", descripcion=get_description("Jumping jacks"), dia_semana="Martes", series=4, repeticiones=30, nota="30 segundos", rutina_id=explorador_adv.id),
            
            # Miércoles
            Ejercicio(nombre="Kettlebell swings", descripcion=get_description("Kettlebell swings"), dia_semana="Miércoles", series=4, repeticiones=15, rutina_id=explorador_adv.id),
            Ejercicio(nombre="Squat jumps", descripcion=get_description("Squat jumps"), dia_semana="Miércoles", series=4, repeticiones=12, rutina_id=explorador_adv.id),
            
            # Jueves
            Ejercicio(nombre="Burpees", descripcion=get_description("Burpees"), dia_semana="Jueves", series=5, repeticiones=20, nota="20 segundos", rutina_id=explorador_adv.id),
            Ejercicio(nombre="High knees", descripcion=get_description("High knees"), dia_semana="Jueves", series=4, repeticiones=30, nota="30 segundos", rutina_id=explorador_adv.id),
            
            # Viernes
            Ejercicio(nombre="Sprint cinta", descripcion=get_description("Sprint cinta"), dia_semana="Viernes", series=10, repeticiones=20, nota="20 seg con 40 seg descanso", rutina_id=explorador_adv.id),
            Ejercicio(nombre="Plancha lateral", descripcion=get_description("Plancha lateral"), dia_semana="Viernes", series=3, repeticiones=30, nota="30 seg por lado", rutina_id=explorador_adv.id),
        ]
        
        for ej in ejercicios_explorador_adv:
            session.add(ej)
        
        session.commit()
        print("✅ Rutinas Explorador creadas exitosamente!")
        print(f"   - {explorador_prin.nombre} ({explorador_prin.nivel}) - 3 días")
        print(f"   - {explorador_adv.nombre} ({explorador_adv.nivel}) - 5 días")

if __name__ == "__main__":
    add_explorador_routines()
