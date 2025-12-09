from typing import Optional, List, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship
from pydantic import validator, Field as PydanticField

if TYPE_CHECKING:
    from .ejercicios import Ejercicio, EjercicioResponse

# Import real para que Pydantic genere correctamente OpenAPI
from .ejercicios import EjercicioResponse

# ===============================================================
# ====================== RUTINAS MODELS =========================
# ===============================================================

class RutinaBase(SQLModel):
    nombre: str
    descripcion: Optional[str] = None
    es_plantilla: bool = Field(default=False)  # True para rutinas pregeneradas
    nivel: Optional[str] = Field(default=None)  # "principiante" o "avanzado"

    @validator("nombre")
    def nombre_no_vacio(cls, v):
        if not v or not v.strip():
            raise ValueError("El nombre de la rutina no puede estar vacío")
        return v
    
    @validator("nivel")
    def validar_nivel(cls, v):
        if v is not None and v not in ["principiante", "avanzado", None]:
            raise ValueError("El nivel debe ser 'principiante' o 'avanzado'")
        return v


class Rutina(RutinaBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True, index=True)

    ejercicios: List["Ejercicio"] = Relationship(
        back_populates="rutina",
        sa_relationship_kwargs={"cascade": "all, delete"}
    )


class RutinaCreate(RutinaBase):
    pass


class RutinaUpdate(SQLModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    es_plantilla: Optional[bool] = None
    nivel: Optional[str] = None

    @validator("nombre")
    def nombre_no_vacio(cls, v):
        if v is not None and not v.strip():
            raise ValueError("El nombre no puede ser vacío")
        return v
    
    @validator("nivel")
    def validar_nivel(cls, v):
        if v is not None and v not in ["principiante", "avanzado", None]:
            raise ValueError("El nivel debe ser 'principiante' o 'avanzado'")
        return v


class RutinaResponse(RutinaBase):
    id: int

    class Config:
        from_attributes = True  # Pydantic v2 reemplaza orm_mode


class RutinaResponseWithExercises(RutinaResponse):
    ejercicios: List[EjercicioResponse] = PydanticField(default_factory=list)

# ⚡ Ya no necesitamos pasar EjercicioResponse a update_forward_refs()
RutinaResponseWithExercises.update_forward_refs()
