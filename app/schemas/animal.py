from datetime import date
from typing import Optional
from pydantic import BaseModel, ConfigDict
from app.models.animal import StatusConservacaoIUCN, SexoAnimal


class AnimalBase(BaseModel):
    especie: str
    nome_popular: Optional[str] = None
    status_conservacao: StatusConservacaoIUCN
    sexo: SexoAnimal = SexoAnimal.INDETERMINADO
    peso_atual_kg: Optional[float] = None
    data_retorno_esperada: Optional[date] = None
    local_resgate: Optional[str] = None
    data_resgate: Optional[date] = None
    data_soltura: Optional[date] = None


class AnimalCreate(AnimalBase):
    pass


class AnimalUpdate(AnimalBase):
    especie: Optional[str] = None
    status_conservacao: Optional[StatusConservacaoIUCN] = None


class AnimalResponse(AnimalBase):
    model_config = ConfigDict(from_attributes=True)

    id: int