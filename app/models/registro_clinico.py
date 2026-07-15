from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base


class RegistroClinico(Base):
    __tablename__ = "registros_clinicos"

    id = Column(Integer, primary_key=True, index=True)
    animal_id = Column(Integer, ForeignKey("animais.id"), nullable=False)

    data_registro = Column(Date, nullable=False)
    peso_kg = Column(Float, nullable=True)
    dieta = Column(Text, nullable=True)
    comportamento_observado = Column(Text, nullable=True)
    historico_medicamentos = Column(Text, nullable=True)
    veterinario_responsavel = Column(String, nullable=True)

    animal = relationship("Animal", back_populates="registros_clinicos")