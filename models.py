from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship

from database import Base


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    perfil_nome = Column(String(255), nullable=False)

    user = relationship("User", back_populates="profile", uselist=False)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    senha = Column(String(255), nullable=False)
    id_perfil = Column(Integer, ForeignKey("profiles.id"), nullable=False, unique=True)

    profile = relationship("Profile", back_populates="user", uselist=False)

    __table_args__ = (
        UniqueConstraint("email", name="uq_users_email"),
        UniqueConstraint("id_perfil", name="uq_users_id_perfil"),
    )
