from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from database import get_session
from models.usuario import Usuario
from auth import get_password_hash, get_current_active_user
from pydantic import BaseModel

router = APIRouter(prefix="/api/usuarios", tags=["usuarios"])

# Esquema para registrar usuario (Input)
class UsuarioCreate(BaseModel):
    username: str
    password: str
    email: str | None = None

# Esquema para mostrar usuario (Output)
class UsuarioRead(BaseModel):
    id: int
    username: str
    email: str | None = None
    role: str = "user"

@router.post("/", response_model=UsuarioRead)
def create_user(user: UsuarioCreate, session: Session = Depends(get_session)):
    # Verificar si ya existe
    statement = select(Usuario).where(Usuario.username == user.username)
    existing_user = session.exec(statement).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    # Crear nuevo usuario
    hashed_password = get_password_hash(user.password)
    db_user = Usuario(
        username=user.username,
        hashed_password=hashed_password,
        email=user.email
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

@router.get("/me", response_model=UsuarioRead)
async def read_users_me(current_user: Usuario = Depends(get_current_active_user)):
    return current_user
