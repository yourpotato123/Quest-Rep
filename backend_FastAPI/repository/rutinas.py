from typing import List, Optional
from sqlalchemy.orm import joinedload
from sqlmodel import Session, select

from models import (
    Rutina, RutinaCreate, RutinaUpdate
)


# ===============================================================
# ==================== RUTINA REPOSITORY ========================
# ===============================================================

class RutinaRepository:
    def __init__(self, session: Session):
        self.session = session

    # Crear
    def create(self, data: RutinaCreate) -> Rutina:
        rutina = Rutina(**data.model_dump())
        self.session.add(rutina)
        self.session.commit()
        self.session.refresh(rutina)
        return rutina

    # Obtener por ID
    def get_by_id(self, rutina_id: int) -> Optional[Rutina]:
        return self.session.get(Rutina, rutina_id)
    
    #Obtener por nombre
    def search_by_name(self, nombre: str) -> List[Rutina]:
        query = select(Rutina).where(Rutina.nombre.ilike(f"%{nombre}%"))
        return self.session.exec(query).all()

    # Obtener todas
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Rutina]:
        query = select(Rutina).offset(skip).limit(limit)
        return self.session.exec(query).all()

    # Actualizar
    def update(self, rutina_id: int, data: RutinaUpdate) -> Optional[Rutina]:
        rutina = self.get_by_id(rutina_id)
        if not rutina:
            return None

        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(rutina, key, value)

        self.session.add(rutina)
        self.session.commit()
        self.session.refresh(rutina)
        return rutina

    # Eliminar
    def delete(self, rutina_id: int) -> bool:
        rutina = self.get_by_id(rutina_id)
        if not rutina:
            return False

        # Eliminación con cascade: ejercicios se borran automáticamente
        self.session.delete(rutina)
        self.session.commit()
        return True

    # Obtener rutina con ejercicios
    def get_with_ejercicios(self, rutina_id: int) -> Optional[Rutina]:
        statement = (
        select(Rutina)
        .where(Rutina.id == rutina_id)
        .options(joinedload(Rutina.ejercicios))
    )
        return self.session.exec(statement).one_or_none()
