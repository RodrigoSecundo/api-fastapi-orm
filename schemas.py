from pydantic import BaseModel, EmailStr, Field


class ProfileBase(BaseModel):
    perfil_nome: str = Field(min_length=1, max_length=255)


class ProfileCreate(ProfileBase):
    pass


class ProfileResponse(ProfileBase):
    id: int

    class Config:
        from_attributes = True


class UserBase(BaseModel):
    nome: str = Field(min_length=1, max_length=255)
    email: EmailStr


class UserCreate(UserBase):
    senha: str = Field(min_length=6, max_length=255)
    profile: ProfileCreate


class UserUpdate(BaseModel):
    nome: str | None = Field(default=None, min_length=1, max_length=255)
    email: EmailStr | None = None
    senha: str | None = Field(default=None, min_length=6, max_length=255)
    profile: ProfileCreate | None = None


class UserResponse(UserBase):
    id: int
    id_perfil: int
    profile: ProfileResponse

    class Config:
        from_attributes = True
