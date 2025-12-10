from typing import List, Optional
from sqlmodel import Session, select
from models import Ejercicio, EjercicioCreate, EjercicioUpdate


# ===============================================================
# =================== EJERCICIO REPOSITORY ======================
# ===============================================================

class EjercicioRepository:
    def __init__(self, session: Session):
        self.session = session

    # Crear ejercicio
    def create(self, data: EjercicioCreate) -> Ejercicio:
        ejercicio = Ejercicio(**data.model_dump())
        self.session.add(ejercicio)
        self.session.commit()
        self.session.refresh(ejercicio)
        return ejercicio

    # Obtener por ID
    def get_by_id(self, ejercicio_id: int) -> Optional[Ejercicio]:
        return self.session.get(Ejercicio, ejercicio_id)

    #Obtener todos    
    def get_all(self) -> List[Ejercicio]:
        query = select(Ejercicio)
        return self.session.exec(query).all()

    # Listar ejercicios de una rutina
    def get_by_rutina(self, rutina_id: int) -> List[Ejercicio]:
        query = select(Ejercicio).where(Ejercicio.rutina_id == rutina_id)
        return self.session.exec(query).all()

    # Actualizar
    def update(self, ejercicio_id: int, data: EjercicioUpdate) -> Optional[Ejercicio]:
        ejercicio = self.get_by_id(ejercicio_id)
        if not ejercicio:
            return None

        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(ejercicio, key, value)

        self.session.add(ejercicio)
        self.session.commit()
        self.session.refresh(ejercicio)
        return ejercicio

    # Eliminar
    def delete(self, ejercicio_id: int) -> bool:
        ejercicio = self.get_by_id(ejercicio_id)
        if not ejercicio:
            return False

        self.session.delete(ejercicio)
        self.session.commit()
        return True
