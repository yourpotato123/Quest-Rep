from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from fastapi import Depends
from sqlmodel import Session
from database import get_session

from database import get_session
from models.ejercicios import Ejercicio, EjercicioBase, EjercicioResponse
from repository import RutinaRepository, EjercicioRepository
from models import (
    RutinaCreate,
    RutinaUpdate,
    RutinaResponse,
    RutinaResponseWithExercises,
    EjercicioCreate,
    EjercicioResponse
)

from auth import get_current_user

router = APIRouter(prefix="/api/rutinas", tags=["Rutinas"], dependencies=[Depends(get_current_user)])


@router.post("/", response_model=RutinaResponse, status_code=status.HTTP_201_CREATED)
def create(data: RutinaCreate, session: Session = Depends(get_session)):
    repo = RutinaRepository(session)
    return repo.create(data)


@router.get("/buscarNombre", response_model=List[RutinaResponse])
def search_rutina(nombre: str, session: Session = Depends(get_session)):
    repo = RutinaRepository(session)
    rutinas = repo.search_by_name(nombre)
    return rutinas

@router.get("/", response_model=List[RutinaResponse])
def get_all(session: Session = Depends(get_session)):
    repo = RutinaRepository(session)
    return repo.get_all()

@router.get("/{rutina_id}", response_model=RutinaResponseWithExercises)
def get(rutina_id: int, session: Session = Depends(get_session)):
    repo = RutinaRepository(session)
    rutina = repo.get_with_ejercicios(rutina_id)

    if not rutina:
        raise HTTPException(404, "Rutina no encontrada")

    return rutina

@router.post("/{rutina_id}/ejercicios", response_model=EjercicioResponse, status_code=201)
def add_ejercicio_a_rutina(rutina_id: int, data: EjercicioCreate, session: Session = Depends(get_session)):
    repo = RutinaRepository(session)

    rutina = repo.get_by_id(rutina_id)
    if not rutina:
        raise HTTPException(404, "Rutina no encontrada")

    data.rutina_id = rutina_id
    ex_repo = EjercicioRepository(session)

    return ex_repo.create(data)

@router.put("/{rutina_id}", response_model=RutinaResponse)
def update(rutina_id: int, data: RutinaUpdate, session: Session = Depends(get_session)):
    repo = RutinaRepository(session)
    rutina = repo.get_by_id(rutina_id)

    if not rutina:
        raise HTTPException(404, "Rutina no encontrada")
    
    # Proteger rutinas plantilla
    if rutina.es_plantilla:
        raise HTTPException(
            status_code=403,
            detail="No se pueden editar rutinas predeterminadas. Son de solo lectura."
        )

    # Actualizar solo los campos que vienen en el body
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(rutina, key, value)

    session.add(rutina)
    session.commit()
    session.refresh(rutina)
    return rutina


@router.delete("/{rutina_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(rutina_id: int, session: Session = Depends(get_session)):
    repo = RutinaRepository(session)
    rutina = repo.get_by_id(rutina_id)
    
    if not rutina:
        raise HTTPException(404, "Rutina no encontrada")
    
    # Proteger rutinas plantilla
    if rutina.es_plantilla:
        raise HTTPException(
            status_code=403,
            detail="No se pueden eliminar rutinas predeterminadas. Son de solo lectura."
        )
    
    deleted = repo.delete(rutina_id)
    return None

@router.get("/{rutina_id}/ejercicios", response_model=List[EjercicioResponse])
def get_ejercicios_de_rutina(rutina_id: int, session: Session = Depends(get_session)):
    repo = RutinaRepository(session)
    rutina = repo.get_by_id(rutina_id)

    if not rutina:
        raise HTTPException(status_code=404, detail="Rutina no encontrada")
    
    # Asumiendo que tu modelo Rutina tiene la relación ejercicios
    ejercicios = rutina.ejercicios  
    return ejercicios

@router.delete("/{rutina_id}/ejercicios/{ejercicio_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_ejercicio_de_rutina(rutina_id: int, ejercicio_id: int, session: Session = Depends(get_session)):
    repo = RutinaRepository(session)

    rutina = repo.get_by_id(rutina_id)
    if not rutina:
        raise HTTPException(404, "Rutina no encontrada")

    ex_repo = EjercicioRepository(session)
    ejercicio = ex_repo.get_by_id(ejercicio_id)

    if not ejercicio:
        raise HTTPException(404, "Ejercicio no encontrado en esta rutina")

    ex_repo.delete(ejercicio_id)  # Eliminar el ejercicio

    return None

@router.post("/{rutina_id}/ejercicios", response_model=EjercicioResponse)
def agregar_ejercicio_a_rutina(
    rutina_id: int,
    ejercicio: EjercicioBase,   # Solo nombre + notas vienen del original
    session: Session = Depends(get_session),
):
    # Duplicamos el ejercicio con rutina_id incluido
    nuevo = Ejercicio(
        nombre=ejercicio.nombre,
        notas=ejercicio.notas,
        rutina_id=rutina_id,
        dia_semana=ejercicio.dia_semana,
        series=ejercicio.series,
        repeticiones=ejercicio.repeticiones,
        peso=ejercicio.peso,
    )

    session.add(nuevo)
    session.commit()
    session.refresh(nuevo)

    return nuevo
