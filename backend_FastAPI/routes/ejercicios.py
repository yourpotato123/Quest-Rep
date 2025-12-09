from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import Session

from database import get_session
from repository import EjercicioRepository
from models import (
    EjercicioCreate,
    EjercicioUpdate,
    EjercicioResponse,
)

from auth import get_current_user

router = APIRouter(prefix="/api/ejercicios", tags=["Ejercicios"], dependencies=[Depends(get_current_user)])

#CREATE
@router.post("/", response_model=EjercicioResponse, status_code=status.HTTP_201_CREATED)
def create_ejercicio(data: EjercicioCreate, session: Session = Depends(get_session)):
    repo = EjercicioRepository(session)
    ejercicio = repo.create(data)
    return ejercicio

#GET ALL
@router.get("/", response_model=List[EjercicioResponse])
def list_ejercicios(session: Session = Depends(get_session)):
    repo = EjercicioRepository(session)
    return repo.get_all()

#GET BY ID
@router.get("/{ejercicio_id}", response_model=EjercicioResponse)
def get_ejercicio(ejercicio_id: int, session: Session = Depends(get_session)):
    repo = EjercicioRepository(session)
    ejercicio = repo.get_by_id(ejercicio_id)

    if not ejercicio:
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado")

    return ejercicio

#   UPDATE
@router.put("/{ejercicio_id}", response_model=EjercicioResponse)
def update_ejercicio(
    ejercicio_id: int,
    data: EjercicioUpdate,
    session: Session = Depends(get_session)
):
    repo = EjercicioRepository(session)
    
    # Check if exercise is locked
    existing = repo.get_by_id(ejercicio_id)
    if existing and existing.es_predeterminado:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="No se pueden modificar los ejercicios predeterminados del sistema"
        )
        
    updated = repo.update(ejercicio_id, data)

    if not updated:
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado")

    return updated

#   DELETE
@router.delete("/{ejercicio_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ejercicio(ejercicio_id: int, session: Session = Depends(get_session)):
    repo = EjercicioRepository(session)
    
    # Check if exercise is locked
    existing = repo.get_by_id(ejercicio_id)
    if existing and existing.es_predeterminado:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="No se pueden eliminar los ejercicios predeterminados del sistema"
        )
        
    deleted = repo.delete(ejercicio_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado")

    return None
