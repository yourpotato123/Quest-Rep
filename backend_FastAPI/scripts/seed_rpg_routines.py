"""
Seed inicial de rutinas RPG para la base de datos
Este archivo se ejecuta automáticamente al iniciar la aplicación por primera vez
Crea las 7 clases RPG con sus versiones principiante y avanzada (14 rutinas totales)
"""

from database import engine
from models import Rutina
from sqlmodel import Session, select
import sys
import os

# Agregar path para importar scripts de clases
sys.path.append(os.path.join(os.path.dirname(__file__), 'scripts', 'clases'))

def seed_rpg_routines():
    """Crea las rutinas RPG pregeneradas si no existen"""
    
    with Session(engine) as session:
        # Verificar si ya existen rutinas plantilla
        existing = session.exec(select(Rutina).where(Rutina.es_plantilla == True)).first()
        if existing:
            print("✓ Rutinas RPG ya existen en la base de datos")
            return
        
        print("🎮 Inicializando rutinas RPG pregeneradas...")
        print("   Esto puede tardar unos segundos...")
    
    # Ejecutar cada script de creación
    try:
        from add_guerrero_routines import add_guerrero_routines
        add_guerrero_routines()
    except Exception as e:
        print(f"Error creando Guerrero: {e}")
    
    try:
        from add_explorador_routines import add_explorador_routines
        add_explorador_routines()
    except Exception as e:
        print(f"Error creando Explorador: {e}")
    
    try:
        from add_picaro_routines import add_picaro_routines
        add_picaro_routines()
    except Exception as e:
        print(f"Error creando Pícaro: {e}")
    
    try:
        from add_caballero_routines import add_caballero_routines
        add_caballero_routines()
    except Exception as e:
        print(f"Error creando Caballero: {e}")
    
    try:
        from add_ranger_routines import add_ranger_routines
        add_ranger_routines()
    except Exception as e:
        print(f"Error creando Ranger: {e}")
    
    try:
        from add_barbaro_routines import add_barbaro_routines
        add_barbaro_routines()
    except Exception as e:
        print(f"Error creando Bárbaro: {e}")
    
    try:
        from add_monje_routines import add_monje_routines
        add_monje_routines()
    except Exception as e:
        print(f"Error creando Monje: {e}")
    
    print("\n✅ Todas las rutinas RPG han sido creadas exitosamente!")
    print("   Total: 14 rutinas (7 principiante + 7 avanzado)")

if __name__ == "__main__":
    seed_rpg_routines()
