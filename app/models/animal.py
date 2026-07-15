import enum
from sqlalchemy import Column, Integer, String, Float, Enum, Date
from sqlalchemy.orm import relationship
from app.database import Base


class StatusConservacaoIUCN(str, enum.Enum):
    LC = "LC" # pouco preocupante
    NT = "NT" # quase ameaçada
    VU = "VU" # vulnerável
    EN = "EN" # em perigo
    CR = "CR" # criticamente em perigo
    EW = "EW" # extinta na natureza
    EX = "EX" # extinta


class SexoAnimal(str, enum.Enum):
    MACHO = "MACHO"
    FEMEA = "FEMEA"
    INDETERMINADO = "INDETERMINADO"


class Animal(Base):
    __tablename__ = "animais"

    id = Column(Integer, primary_key=True, index=True)
    especie = Column(String, nullable=False, index=True)
    nome_popular = Column(String, nullable=True)
    status_conservacao = Column(Enum(StatusConservacaoIUCN), nullable=False)
    sexo = Column(Enum(SexoAnimal), default=SexoAnimal.INDETERMINADO)
    peso_atual_kg = Column(Float, nullable=True)
    data_retorno_esperada = Column(Date, nullable=True)
    local_resgate = Column(String, nullable=True)
    data_resgate = Column(Date, nullable=True)
    data_soltura = Column(Date, nullable=True)

    registros_clinicos = relationship(
        "RegistroClinico", back_populates="animal", cascade="all, delete-orphan"
    )