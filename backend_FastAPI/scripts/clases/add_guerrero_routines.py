"""
Script para agregar rutinas Guerrero (Full Body Strength)
Ejecutar con: python add_guerrero_routines.py
"""

from database import engine
from models import Rutina, Ejercicio
from sqlmodel import Session, select

from scripts.data.exercises_catalog import get_description

def add_guerrero_routines():
    with Session(engine) as session:
        print("🎮 Creando rutinas Guerrero (Full Body Strength)...")
        
        # ===== GUERRERO PRINCIPIANTE (3 días) =====
        guerrero_prin = Rutina(
            nombre="Guerrero - Full Body Strength",
            descripcion="Entrenamiento de cuerpo completo enfocado en fuerza y resistencia muscular. Ideal para principiantes que buscan ganar fuerza general.",
            es_plantilla=True,
            nivel="principiante"
        )
        session.add(guerrero_prin)
        session.commit()
        session.refresh(guerrero_prin)
        
        # Ejercicios Guerrero Principiante
        ejercicios_guerrero_prin = [
            # Día 1 (Lunes)
            Ejercicio(nombre="Sentadilla con barra", descripcion=get_description("Sentadilla con barra"), dia_semana="Lunes", series=4, repeticiones=8, rutina_id=guerrero_prin.id),
            Ejercicio(nombre="Press de banca", descripcion=get_description("Press de banca"), dia_semana="Lunes", series=4, repeticiones=8, rutina_id=guerrero_prin.id),
            Ejercicio(nombre="Remo con barra", descripcion=get_description("Remo con barra"), dia_semana="Lunes", series=3, repeticiones=10, rutina_id=guerrero_prin.id),
            Ejercicio(nombre="Plancha", descripcion=get_description("Plancha"), dia_semana="Lunes", series=3, repeticiones=45, nota="45 segundos", rutina_id=guerrero_prin.id),
            
            # Día 2 (Miércoles)
            Ejercicio(nombre="Peso muerto", descripcion=get_description("Peso muerto"), dia_semana="Miércoles", series=4, repeticiones=6, rutina_id=guerrero_prin.id),
            Ejercicio(nombre="Press militar", descripcion=get_description("Press militar"), dia_semana="Miércoles", series=3, repeticiones=10, rutina_id=guerrero_prin.id),
            Ejercicio(nombre="Dominadas (asistidas si hace falta)", descripcion=get_description("Dominadas (asistidas si hace falta)"), dia_semana="Miércoles", series=3, repeticiones=8, rutina_id=guerrero_prin.id),
            Ejercicio(nombre="Crunch abdominal", descripcion=get_description("Crunch abdominal"), dia_semana="Miércoles", series=3, repeticiones=15, rutina_id=guerrero_prin.id),
            
            # Día 3 (Viernes)
            Ejercicio(nombre="Zancadas con mancuernas", descripcion=get_description("Zancadas con mancuernas"), dia_semana="Viernes", series=3, repeticiones=12, nota="cada pierna", rutina_id=guerrero_prin.id),
            Ejercicio(nombre="Fondos en paralelas", descripcion=get_description("Fondos en paralelas"), dia_semana="Viernes", series=3, repeticiones=10, rutina_id=guerrero_prin.id),
            Ejercicio(nombre="Jalón al pecho", descripcion=get_description("Jalón al pecho"), dia_semana="Viernes", series=3, repeticiones=12, rutina_id=guerrero_prin.id),
            Ejercicio(nombre="Superman", descripcion=get_description("Superman"), dia_semana="Viernes", series=3, repeticiones=12, rutina_id=guerrero_prin.id),
        ]
        
        for ej in ejercicios_guerrero_prin:
            session.add(ej)
        
        # ===== GUERRERO AVANZADO (5 días) =====
        guerrero_adv = Rutina(
            nombre="Guerrero - Full Body Strength Pro",
            descripcion="Entrenamiento de cuerpo completo enfocado en fuerza y resistencia muscular. Para avanzados que buscan ganar fuerza general.",
            es_plantilla=True,
            nivel="avanzado"
        )
        session.add(guerrero_adv)
        session.commit()
        session.refresh(guerrero_adv)
        
        # Ejercicios Guerrero Avanzado
        ejercicios_guerrero_adv = [
            # Lunes (Pierna)
            Ejercicio(nombre="Sentadilla con barra", descripcion=get_description("Sentadilla con barra"), dia_semana="Lunes", series=4, repeticiones=8, rutina_id=guerrero_adv.id),
            Ejercicio(nombre="Zancadas", descripcion=get_description("Zancadas"), dia_semana="Lunes", series=3, repeticiones=12, rutina_id=guerrero_adv.id),
            Ejercicio(nombre="Peso muerto rumano", descripcion=get_description("Peso muerto rumano"), dia_semana="Lunes", series=3, repeticiones=10, rutina_id=guerrero_adv.id),
            
            # Martes (Pecho)
            Ejercicio(nombre="Press de banca", descripcion=get_description("Press de banca"), dia_semana="Martes", series=4, repeticiones=8, rutina_id=guerrero_adv.id),
            Ejercicio(nombre="Fondos", descripcion=get_description("Fondos"), dia_semana="Martes", series=3, repeticiones=10, rutina_id=guerrero_adv.id),
            Ejercicio(nombre="Flexiones", descripcion=get_description("Flexiones"), dia_semana="Martes", series=3, repeticiones=12, rutina_id=guerrero_adv.id),
            
            # Miércoles (Espalda/Core)
            Ejercicio(nombre="Remo con barra", descripcion=get_description("Remo con barra"), dia_semana="Miércoles", series=4, repeticiones=8, rutina_id=guerrero_adv.id),
            Ejercicio(nombre="Dominadas", descripcion=get_description("Dominadas"), dia_semana="Miércoles", series=3, repeticiones=8, rutina_id=guerrero_adv.id),
            Ejercicio(nombre="Plancha", descripcion=get_description("Plancha"), dia_semana="Miércoles", series=3, repeticiones=45, nota="45 segundos", rutina_id=guerrero_adv.id),
            
            # Jueves (Hombros/Brazos)
            Ejercicio(nombre="Press militar", descripcion=get_description("Press militar"), dia_semana="Jueves", series=4, repeticiones=10, rutina_id=guerrero_adv.id),
            Ejercicio(nombre="Curl bíceps con mancuerna", descripcion=get_description("Curl bíceps con mancuerna"), dia_semana="Jueves", series=3, repeticiones=12, rutina_id=guerrero_adv.id),
            Ejercicio(nombre="Tríceps en polea", descripcion=get_description("Tríceps en polea"), dia_semana="Jueves", series=3, repeticiones=12, rutina_id=guerrero_adv.id),
            
            # Viernes (Pierna/Core)
            Ejercicio(nombre="Peso muerto", descripcion=get_description("Peso muerto"), dia_semana="Viernes", series=4, repeticiones=6, rutina_id=guerrero_adv.id),
            Ejercicio(nombre="Sentadilla búlgara", descripcion=get_description("Sentadilla búlgara"), dia_semana="Viernes", series=3, repeticiones=12, nota="cada pierna", rutina_id=guerrero_adv.id),
            Ejercicio(nombre="Crunch", descripcion=get_description("Crunch"), dia_semana="Viernes", series=3, repeticiones=15, rutina_id=guerrero_adv.id),
        ]
        
        for ej in ejercicios_guerrero_adv:
            session.add(ej)
        
        session.commit()
        print("✅ Rutinas Guerrero creadas exitosamente!")
        print(f"   - {guerrero_prin.nombre} ({guerrero_prin.nivel}) - 3 días")
        print(f"   - {guerrero_adv.nombre} ({guerrero_adv.nivel}) - 5 días")

if __name__ == "__main__":
    add_guerrero_routines()
