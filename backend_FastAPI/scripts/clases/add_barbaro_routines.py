"""
Script para agregar rutinas Bárbaro (Strength & Hypertrophy)
Ejecutar con: python add_barbaro_routines.py
"""

from database import engine
from models import Rutina, Ejercicio
from sqlmodel import Session
from scripts.data.exercises_catalog import get_description

def add_barbaro_routines():
    with Session(engine) as session:
        print("🎮 Creando rutinas Bárbaro (Strength & Hypertrophy)...")
        
        # ===== BÁRBARO PRINCIPIANTE (3 días) =====
        barbaro_prin = Rutina(
            nombre="Bárbaro - Strength & Hypertrophy",
            descripcion="Mezcla de fuerza y volumen muscular, alternando cargas pesadas y repeticiones moderadas para crecimiento muscular.",
            es_plantilla=True,
            nivel="principiante"
        )
        session.add(barbaro_prin)
        session.commit()
        session.refresh(barbaro_prin)
        
        # Ejercicios Bárbaro Principiante
        ejercicios_barbaro_prin = [
            # Día 1 (Lunes)
            Ejercicio(nombre="Press de banca", descripcion=get_description("Press de banca"), dia_semana="Lunes", series=4, repeticiones=8, rutina_id=barbaro_prin.id),
            Ejercicio(nombre="Remo con barra", descripcion=get_description("Remo con barra"), dia_semana="Lunes", series=4, repeticiones=10, rutina_id=barbaro_prin.id),
            Ejercicio(nombre="Curl bíceps", descripcion=get_description("Curl bíceps"), dia_semana="Lunes", series=3, repeticiones=12, rutina_id=barbaro_prin.id),
            
            # Día 2 (Miércoles)
            Ejercicio(nombre="Sentadilla", descripcion=get_description("Sentadilla"), dia_semana="Miércoles", series=4, repeticiones=8, rutina_id=barbaro_prin.id),
            Ejercicio(nombre="Peso muerto", descripcion=get_description("Peso muerto"), dia_semana="Miércoles", series=3, repeticiones=6, rutina_id=barbaro_prin.id),
            Ejercicio(nombre="Gemelos de pie", descripcion=get_description("Gemelos de pie"), dia_semana="Miércoles", series=3, repeticiones=15, rutina_id=barbaro_prin.id),
            
            # Día 3 (Viernes)
            Ejercicio(nombre="Press militar", descripcion=get_description("Press militar"), dia_semana="Viernes", series=4, repeticiones=8, rutina_id=barbaro_prin.id),
            Ejercicio(nombre="Dominadas", descripcion=get_description("Dominadas"), dia_semana="Viernes", series=3, repeticiones=8, rutina_id=barbaro_prin.id),
            Ejercicio(nombre="Fondos", descripcion=get_description("Fondos"), dia_semana="Viernes", series=3, repeticiones=10, rutina_id=barbaro_prin.id),
        ]
        
        for ej in ejercicios_barbaro_prin:
            session.add(ej)
        
        # ===== BÁRBARO AVANZADO (5 días) =====
        barbaro_adv = Rutina(
            nombre="Bárbaro - Strength & Hypertrophy Pro",
            descripcion="Mezcla avanzada de fuerza y volumen muscular, alternando cargas pesadas y repeticiones moderadas para máximo crecimiento muscular.",
            es_plantilla=True,
            nivel="avanzado"
        )
        session.add(barbaro_adv)
        session.commit()
        session.refresh(barbaro_adv)
        
        # Ejercicios Bárbaro Avanzado
        ejercicios_barbaro_adv = [
            # Lunes (Pecho/Bíceps)
            Ejercicio(nombre="Press de banca", descripcion=get_description("Press de banca"), dia_semana="Lunes", series=4, repeticiones=8, rutina_id=barbaro_adv.id),
            Ejercicio(nombre="Curl bíceps", descripcion=get_description("Curl bíceps"), dia_semana="Lunes", series=3, repeticiones=12, rutina_id=barbaro_adv.id),
            
            # Martes (Pierna)
            Ejercicio(nombre="Sentadilla", descripcion=get_description("Sentadilla"), dia_semana="Martes", series=4, repeticiones=8, rutina_id=barbaro_adv.id),
            Ejercicio(nombre="Peso muerto rumano", descripcion=get_description("Peso muerto rumano"), dia_semana="Martes", series=3, repeticiones=10, rutina_id=barbaro_adv.id),
            Ejercicio(nombre="Gemelos", descripcion=get_description("Gemelos"), dia_semana="Martes", series=3, repeticiones=15, rutina_id=barbaro_adv.id),
            
            # Miércoles (Espalda/Tríceps)
            Ejercicio(nombre="Remo con barra", descripcion=get_description("Remo con barra"), dia_semana="Miércoles", series=4, repeticiones=10, rutina_id=barbaro_adv.id),
            Ejercicio(nombre="Fondos", descripcion=get_description("Fondos"), dia_semana="Miércoles", series=3, repeticiones=10, rutina_id=barbaro_adv.id),
            
            # Jueves (Hombros/Core)
            Ejercicio(nombre="Press militar", descripcion=get_description("Press militar"), dia_semana="Jueves", series=4, repeticiones=8, rutina_id=barbaro_adv.id),
            Ejercicio(nombre="Elevaciones laterales", descripcion=get_description("Elevaciones laterales"), dia_semana="Jueves", series=3, repeticiones=12, rutina_id=barbaro_adv.id),
            Ejercicio(nombre="Plank", descripcion=get_description("Plank"), dia_semana="Jueves", series=3, repeticiones=1, nota="1 minuto", rutina_id=barbaro_adv.id),
            
            # Viernes (Pierna/Full Body)
            Ejercicio(nombre="Peso muerto", descripcion=get_description("Peso muerto"), dia_semana="Viernes", series=3, repeticiones=6, rutina_id=barbaro_adv.id),
            Ejercicio(nombre="Zancadas", descripcion=get_description("Zancadas"), dia_semana="Viernes", series=3, repeticiones=12, rutina_id=barbaro_adv.id),
            Ejercicio(nombre="Dominadas", descripcion=get_description("Dominadas"), dia_semana="Viernes", series=3, repeticiones=8, rutina_id=barbaro_adv.id),
        ]
        
        for ej in ejercicios_barbaro_adv:
            session.add(ej)
        
        session.commit()
        print("✅ Rutinas Bárbaro creadas exitosamente!")
        print(f"   - {barbaro_prin.nombre} ({barbaro_prin.nivel}) - 3 días")
        print(f"   - {barbaro_adv.nombre} ({barbaro_adv.nivel}) - 5 días")

if __name__ == "__main__":
    add_barbaro_routines()
