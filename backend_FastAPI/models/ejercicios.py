from typing import Optional, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship
from pydantic import validator

if TYPE_CHECKING:
    from .rutinas import Rutina
# ===============================================================
# ===================== EJERCICIO MODELS ========================
# ===============================================================
class EjercicioBase(SQLModel):
    nombre: str
    descripcion: Optional[str] = None
    repeticiones: Optional[int] = None
    series: Optional[int] = None
    nota: Optional[str] = None
    peso: Optional[float] = None
    peso: Optional[float] = None
    dia_semana: Optional[str] = None
    es_predeterminado: bool = Field(default=False)

    @validator("nombre")
    def nombre_no_vacio(cls, v):
        if not v or not v.strip():
            raise ValueError("El nombre del ejercicio no puede estar vacío")
        return v

    @validator("repeticiones", "series", "peso")
    def valores_positivos(cls, v):
        if v is not None and v <= 0:
            raise ValueError("Debe ser un número mayor a 0")
        return v

class Ejercicio(EjercicioBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True, index=True)
    # rutina_id es opcional: un ejercicio puede existir sin pertenecer aún a una rutina
    rutina_id: Optional[int] = Field(default=None, foreign_key="rutina.id", index=True)
    rutina: Optional["Rutina"] = Relationship(back_populates="ejercicios")

class EjercicioCreate(EjercicioBase):
    # rutina_id opcional en la creación
    rutina_id: Optional[int] = None

class EjercicioUpdate(SQLModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    repeticiones: Optional[int] = None
    series: Optional[int] = None
    nota: Optional[str] = None
    peso: Optional[float] = None
    dia_semana: Optional[str] = None
    rutina_id: Optional[int] = None

    @validator("nombre")
    def nombre_no_vacio(cls, v):
        if v is not None and not v.strip():
            raise ValueError("El nombre no puede ser vacío")
        return v

class EjercicioResponse(EjercicioBase):
    id: int
    rutina_id: Optional[int] = None

    class Config:
        orm_mode = True