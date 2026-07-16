from datetime import date
from typing import Optional
from pydantic import BaseModel, ConfigDict


class RegistroClinicoBase(BaseModel):
    data_registro: date
    peso_kg: Optional[float] = None
    dieta: Optional[str] = None
    comportamento_observado: Optional[str] = None
    historico_medicamentos: Optional[str] = None
    veterinario_responsavel: Optional[str] = None


class RegistroClinicoCreate(RegistroClinicoBase):
    pass


class RegistroClinicoUpdate(RegistroClinicoBase):
    data_registro: Optional[date] = None


class RegistroClinicoResponse(RegistroClinicoBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    animal_id: int