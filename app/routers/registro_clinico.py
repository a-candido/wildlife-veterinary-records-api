from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app import crud, schemas

router = APIRouter(prefix="/animais/{animal_id}/registros", tags=["Registros Clínicos"])


@router.post("/", response_model=schemas.RegistroClinicoResponse, status_code=status.HTTP_201_CREATED)
def criar_registro(animal_id: int, registro: schemas.RegistroClinicoCreate, db: Session = Depends(get_db)):
    animal = crud.animal.buscar_animal(db, animal_id)
    if not animal:
        raise HTTPException(status_code=404, detail="Animal não encontrado")
    return crud.registro_clinico.criar_registro(db, animal_id, registro)


@router.get("/", response_model=list[schemas.RegistroClinicoResponse])
def listar_registros(animal_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    animal = crud.animal.buscar_animal(db, animal_id)
    if not animal:
        raise HTTPException(status_code=404, detail="Animal não encontrado")
    return crud.registro_clinico.listar_registros_por_animal(db, animal_id, skip, limit)


@router.get("/{registro_id}", response_model=schemas.RegistroClinicoResponse)
def buscar_registro(animal_id: int, registro_id: int, db: Session = Depends(get_db)):
    registro = crud.registro_clinico.buscar_registro(db, registro_id)
    if not registro or registro.animal_id != animal_id:
        raise HTTPException(status_code=404, detail="Registro não encontrado")
    return registro


@router.put("/{registro_id}", response_model=schemas.RegistroClinicoResponse)
def atualizar_registro(
        animal_id: int,
        registro_id: int,
        registro: schemas.RegistroClinicoUpdate,
        db: Session = Depends(get_db),
):
    registro_existente = crud.registro_clinico.buscar_registro(db, registro_id)
    if not registro_existente or registro_existente.animal_id != animal_id:
        raise HTTPException(status_code=404, detail="Registro não encontrado")
    return crud. registro_clinico.atualizar_registro(db, registro_id, registro)


@router.delete("/{registro_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_registro(animal_id: int, registro_id: int, db: Session = Depends(get_db)):
    registro_existente = crud.registro_clinico.buscar_registro(db, registro_id)
    if not registro_existente or registro_existente.animal_id != animal_id:
        raise HTTPException(status_code=404, detail="Registro não encontrado")
    crud.registro_clinico.deletar_registro(db, registro_id)