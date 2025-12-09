
from database import engine
from models import Ejercicio
from sqlmodel import Session, select

def dump_exercises():
    with Session(engine) as session:
        statement = select(Ejercicio).where(Ejercicio.rutina_id == None)
        results = session.exec(statement).all()
        
        with open("exercises_dump_clean.txt", "w", encoding="utf-8") as f:
            f.write(f"# Found {len(results)} global exercises.\n")
            f.write("ejercicios = [\n")
            for ex in results:
                nombre = ex.nombre.replace('"', '\\"')
                desc = f'"{ex.descripcion.replace('"', '\\"')}"' if ex.descripcion else "None"
                nota = f'"{ex.nota.replace('"', '\\"')}"' if ex.nota else "None"
                series = ex.series if ex.series is not None else "None"
                reps = ex.repeticiones if ex.repeticiones is not None else "None"
                peso = ex.peso if ex.peso is not None else "None"
                
                f.write(f'    Ejercicio(nombre="{nombre}", descripcion={desc}, series={series}, repeticiones={reps}, peso={peso}, nota={nota}),\n')
            f.write("]\n")

if __name__ == "__main__":
    dump_exercises()
