from sqlalchemy.orm import Session
from app.models.animal import Animal
from app.schemas.animal import AnimalCreate, AnimalUpdate


def criar_animal(db: Session, animal: AnimalCreate) -> Animal:
    novo_animal = Animal(**animal.model_dump())
    db.add(novo_animal)
    db.commit()
    db.refresh(novo_animal)
    return novo_animal


def listar_animais(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Animal).offset(skip).limit(limit).all()


def buscar_animal(db: Session, animal_id: int) -> Animal | None:
    return db.query(Animal).filter(Animal.id == animal_id).first()


def atualizar_animal(db: Session, animal_id: int, animal_update: AnimalUpdate) -> Animal | None:
    animal_existente = buscar_animal(db, animal_id)
    if not animal_existente:
        return None

    dados_atualizados = animal_update.model_dump(exclude_unset=True)
    for campo, valor in dados_atualizados.items():
        setattr(animal_existente, campo, valor)

    db.commit()
    db.refresh(animal_existente)
    return animal_existente


def deletar_animal(db: Session, animal_id: int) -> bool:
    animal_existente = buscar_animal(db, animal_id)
    if not animal_existente:
        return False

    db.delete(animal_existente)
    db.commit()
    return True