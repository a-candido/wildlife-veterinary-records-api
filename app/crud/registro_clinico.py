from sqlalchemy.orm import Session
from app.models.registro_clinico import RegistroClinico
from app.schemas.registro_clinico import RegistroClinicoCreate, RegistroClinicoUpdate


def criar_registro(db: Session, animal_id: int, registro: RegistroClinicoCreate) -> RegistroClinico:
    novo_registro = RegistroClinico(**registro.model_dump(), animal_id=animal_id)
    db.add(novo_registro)
    db.commit()
    db.refresh(novo_registro)
    return novo_registro


def listar_registros_por_animal(db: Session, animal_id: int, skip: int = 0, limit: int = 100):
    return (
        db.query(RegistroClinico)
        .filter(RegistroClinico.animal_id == animal_id)
        .offset(skip)
        .limit(limit)
        .all()
    )


def buscar_registro(db: Session, registro_id: int) -> RegistroClinico | None:
    return db.query(RegistroClinico).filter(RegistroClinico.id == registro_id).first()


def atualizar_registro(
    db: Session, registro_id: int, registro_update: RegistroClinicoUpdate
) -> RegistroClinico | None:
    registro_existente = buscar_registro(db, registro_id)
    if not registro_existente:
        return None

    dados_atualizados = registro_update.model_dump(exclude_unset=True)
    for campo, valor in dados_atualizados.items():
        setattr(registro_existente, campo, valor)

    db.commit()
    db.refresh(registro_existente)
    return registro_existente


def deletar_registro(db: Session, registro_id: int) -> bool:
    registro_existente = buscar_registro(db, registro_id)
    if not registro_existente:
        return False

    db.delete(registro_existente)
    db.commit()
    return True