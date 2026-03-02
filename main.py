from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from database import Base, engine, get_db
from models import Profile, User
from schemas import UserCreate, UserResponse, UserUpdate

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/api/usuarios", response_model=UserResponse, status_code=201)
def criar_usuario(payload: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=409, detail="Email já cadastrado")

    profile = Profile(perfil_nome=payload.profile.perfil_nome)
    user = User(
        nome=payload.nome,
        email=payload.email,
        senha=payload.senha,
        profile=profile,
    )

    db.add(user)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email já cadastrado")

    db.refresh(user)
    return user


@app.get("/api/usuarios", response_model=list[UserResponse])
def listar_usuarios(db: Session = Depends(get_db)):
    return db.query(User).options(joinedload(User.profile)).all()


@app.get("/api/usuarios/{user_id}", response_model=UserResponse)
def buscar_usuario(user_id: int, db: Session = Depends(get_db)):
    user = (
        db.query(User)
        .options(joinedload(User.profile))
        .filter(User.id == user_id)
        .first()
    )

    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    return user


@app.put("/api/usuarios/{user_id}", response_model=UserResponse)
def atualizar_usuario(user_id: int, payload: UserUpdate, db: Session = Depends(get_db)):
    user = (
        db.query(User)
        .options(joinedload(User.profile))
        .filter(User.id == user_id)
        .first()
    )

    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    if payload.email and payload.email != user.email:
        email_exists = db.query(User).filter(User.email == payload.email).first()
        if email_exists:
            raise HTTPException(status_code=409, detail="Email já cadastrado")
        user.email = payload.email

    if payload.nome:
        user.nome = payload.nome

    if payload.senha:
        user.senha = payload.senha

    if payload.profile:
        user.profile.perfil_nome = payload.profile.perfil_nome

    db.commit()
    db.refresh(user)
    return user


@app.delete("/api/usuarios/{user_id}")
def deletar_usuario(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    profile = user.profile

    db.delete(user)
    if profile:
        db.delete(profile)

    db.commit()
    return {"mensagem": "Usuário removido com sucesso"}