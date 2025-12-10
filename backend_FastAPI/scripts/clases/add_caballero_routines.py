"""
Script para agregar rutinas Caballero (Upper/Lower Split)
Ejecutar con: python add_caballero_routines.py
"""

from database import engine
from models import Rutina, Ejercicio
from sqlmodel import Session
from scripts.data.exercises_catalog import get_description

def add_caballero_routines():
    with Session(engine) as session:
        print("🎮 Creando rutinas Caballero (Upper/Lower Split)...")
        
        # ===== CABALLERO PRINCIPIANTE (3 días) =====
        caballero_prin = Rutina(
            nombre="Caballero - Upper/Lower Split",
            descripcion="Rutina dividida en días de tren superior y tren inferior, permitiendo enfocarse en fuerza y definición muscular.",
            es_plantilla=True,
            nivel="principiante"
        )
        session.add(caballero_prin)
        session.commit()
        session.refresh(caballero_prin)
        
        # Ejercicios Caballero Principiante
        ejercicios_caballero_prin = [
            # Día 1 (Lunes - Upper)
            Ejercicio(nombre="Press de banca", descripcion=get_description("Press de banca"), dia_semana="Lunes", series=4, repeticiones=8, rutina_id=caballero_prin.id),
            Ejercicio(nombre="Remo con barra", descripcion=get_description("Remo con barra"), dia_semana="Lunes", series=4, repeticiones=10, rutina_id=caballero_prin.id),
            Ejercicio(nombre="Press militar", descripcion=get_description("Press militar"), dia_semana="Lunes", series=3, repeticiones=10, rutina_id=caballero_prin.id),
            
            # Día 2 (Miércoles - Lower)
            Ejercicio(nombre="Sentadilla", descripcion=get_description("Sentadilla"), dia_semana="Miércoles", series=4, repeticiones=8, rutina_id=caballero_prin.id),
            Ejercicio(nombre="Peso muerto rumano", descripcion=get_description("Peso muerto rumano"), dia_semana="Miércoles", series=3, repeticiones=10, rutina_id=caballero_prin.id),
            Ejercicio(nombre="Zancadas", descripcion=get_description("Zancadas"), dia_semana="Miércoles", series=3, repeticiones=12, nota="por pierna", rutina_id=caballero_prin.id),
            
            # Día 3 (Viernes - Upper)
            Ejercicio(nombre="Pull-ups", descripcion=get_description("Pull-ups"), dia_semana="Viernes", series=3, repeticiones=8, rutina_id=caballero_prin.id),
            Ejercicio(nombre="Fondos en paralelas", descripcion=get_description("Fondos en paralelas"), dia_semana="Viernes", series=3, repeticiones=10, rutina_id=caballero_prin.id),
            Ejercicio(nombre="Curl bíceps", descripcion=get_description("Curl bíceps"), dia_semana="Viernes", series=3, repeticiones=12, rutina_id=caballero_prin.id),
        ]
        
        for ej in ejercicios_caballero_prin:
            session.add(ej)
        
        # ===== CABALLERO AVANZADO (5 días) =====
        caballero_adv = Rutina(
            nombre="Caballero - Upper/Lower Split Pro",
            descripcion="Rutina avanzada dividida en días de tren superior y tren inferior, permitiendo enfocarse en fuerza y definición muscular.",
            es_plantilla=True,
            nivel="avanzado"
        )
        session.add(caballero_adv)
        session.commit()
        session.refresh(caballero_adv)
        
        # Ejercicios Caballero Avanzado
        ejercicios_caballero_adv = [
            # Lunes (Upper)
            Ejercicio(nombre="Press de banca", descripcion=get_description("Press de banca"), dia_semana="Lunes", series=4, repeticiones=8, rutina_id=caballero_adv.id),
            Ejercicio(nombre="Remo con barra", descripcion=get_description("Remo con barra"), dia_semana="Lunes", series=4, repeticiones=10, rutina_id=caballero_adv.id),
            Ejercicio(nombre="Press militar", descripcion=get_description("Press militar"), dia_semana="Lunes", series=3, repeticiones=10, rutina_id=caballero_adv.id),
            
            # Martes (Lower)
            Ejercicio(nombre="Sentadilla", descripcion=get_description("Sentadilla"), dia_semana="Martes", series=4, repeticiones=8, rutina_id=caballero_adv.id),
            Ejercicio(nombre="Peso muerto rumano", descripcion=get_description("Peso muerto rumano"), dia_semana="Martes", series=3, repeticiones=10, rutina_id=caballero_adv.id),
            Ejercicio(nombre="Zancadas", descripcion=get_description("Zancadas"), dia_semana="Martes", series=3, repeticiones=12, nota="por pierna", rutina_id=caballero_adv.id),
            
            # Miércoles (Upper)
            Ejercicio(nombre="Pull-ups", descripcion=get_description("Pull-ups"), dia_semana="Miércoles", series=3, repeticiones=8, rutina_id=caballero_adv.id),
            Ejercicio(nombre="Fondos", descripcion=get_description("Fondos"), dia_semana="Miércoles", series=3, repeticiones=10, rutina_id=caballero_adv.id),
            Ejercicio(nombre="Curl bíceps", descripcion=get_description("Curl bíceps"), dia_semana="Miércoles", series=3, repeticiones=12, rutina_id=caballero_adv.id),
            
            # Jueves (Lower)
            Ejercicio(nombre="Peso muerto", descripcion=get_description("Peso muerto"), dia_semana="Jueves", series=4, repeticiones=6, rutina_id=caballero_adv.id),
            Ejercicio(nombre="Prensa de pierna", descripcion=get_description("Prensa de pierna"), dia_semana="Jueves", series=3, repeticiones=12, rutina_id=caballero_adv.id),
            Ejercicio(nombre="Gemelos", descripcion=get_description("Gemelos"), dia_semana="Jueves", series=3, repeticiones=15, rutina_id=caballero_adv.id),
            
            # Viernes (Upper/Core)
            Ejercicio(nombre="Press de banca inclinado", descripcion=get_description("Press de banca inclinado"), dia_semana="Viernes", series=4, repeticiones=8, rutina_id=caballero_adv.id),
            Ejercicio(nombre="Remo con mancuerna", descripcion=get_description("Remo con mancuerna"), dia_semana="Viernes", series=3, repeticiones=10, rutina_id=caballero_adv.id),
            Ejercicio(nombre="Plank", descripcion=get_description("Plank"), dia_semana="Viernes", series=3, repeticiones=1, nota="1 minuto", rutina_id=caballero_adv.id),
        ]
        
        for ej in ejercicios_caballero_adv:
            session.add(ej)
        
        session.commit()
        print("✅ Rutinas Caballero creadas exitosamente!")
        print(f"   - {caballero_prin.nombre} ({caballero_prin.nivel}) - 3 días")
        print(f"   - {caballero_adv.nombre} ({caballero_adv.nivel}) - 5 días")

if __name__ == "__main__":
    add_caballero_routines()
