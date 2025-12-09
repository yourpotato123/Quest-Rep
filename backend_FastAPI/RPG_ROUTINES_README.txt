# Rutinas RPG Pregeneradas

Este sistema incluye 7 clases RPG con rutinas pregeneradas que se crean automáticamente al iniciar la aplicación por primera vez.

## Clases Disponibles

Cada clase tiene 2 versiones:
- **Principiante**: 3 días por semana (Lunes, Miércoles, Viernes)
- **Avanzado**: 5 días por semana (Lunes a Viernes)

### 1. Guerrero (Full Body Strength)
Entrenamiento de cuerpo completo enfocado en fuerza y resistencia muscular.

### 2. Explorador (HIIT Cardio)
Entrenamiento interválico de alta intensidad para resistencia cardiovascular.

### 3. Pícaro (CrossFit)
Rutinas variadas que combinan fuerza, cardio y gimnasia funcional.

### 4. Caballero (Upper/Lower Split)
Rutina dividida en días de tren superior y tren inferior.

### 5. Ranger (Functional Training)
Entrenamiento funcional para movimientos cotidianos y estabilidad.

### 6. Bárbaro (Strength & Hypertrophy)
Mezcla de fuerza y volumen muscular para crecimiento.

### 7. Monje (Cardio + Core)
Enfocado en resistencia cardiovascular y fortalecimiento del core.

## Instalación Automática

Las rutinas se crean automáticamente cuando:
1. Instalas las dependencias: `pip install -r requirements.txt`
2. Inicias el servidor: `uvicorn main:app --reload`

El sistema verifica si ya existen rutinas plantilla y solo las crea si no están presentes.

## Scripts Disponibles

- `seed_rpg_routines.py` - Script maestro que ejecuta todos los seeds
- `add_guerrero_routines.py` - Crea rutinas de Guerrero
- `add_explorador_routines.py` - Crea rutinas de Explorador
- `add_picaro_routines.py` - Crea rutinas de Pícaro
- `add_caballero_routines.py` - Crea rutinas de Caballero
- `add_ranger_routines.py` - Crea rutinas de Ranger
- `add_barbaro_routines.py` - Crea rutinas de Bárbaro
- `add_monje_routines.py` - Crea rutinas de Monje

## Ejecución Manual

Si necesitas recrear las rutinas manualmente:

```bash
# Activar entorno virtual
.venv\Scripts\activate

# Ejecutar seed completo
python seed_rpg_routines.py

# O ejecutar clases individuales
python add_guerrero_routines.py
python add_explorador_routines.py
# etc...
```

## Características

- ✅ Rutinas de solo lectura (no editables ni eliminables)
- ✅ Badge visual con nivel (PRINCIPIANTE/AVANZADO)
- ✅ Borde morado distintivo
- ✅ Ejercicios predefinidos con series, repeticiones y notas
- ✅ Organizados por día de la semana

## Total de Rutinas

**14 rutinas pregeneradas**:
- 7 nivel principiante
- 7 nivel avanzado
