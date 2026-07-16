from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app import crud, schemas

router = APIRouter(prefix="/animais", tags=["Animais"])


@router.post("/", response_model=schemas.AnimalResponse, status_code=status.HTTP_201_CREATED)
def criar_animal(animal: schemas.AnimalCreate, db: Session = Depends(get_db)):
    return crud.animal.criar_animal(db, animal)


@router.get("/", response_model=list[schemas.AnimalResponse])
def listar_animais(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.animal.listar_animais(db,skip,limit)


@router.get("/{animal_id}", response_model=schemas.AnimalResponse)
def buscar_animal(animal_id: int, db: Session = Depends(get_db)):
    animal = crud.animal.buscar_animal(db, animal_id)
    if not animal:
        raise HTTPException(status_code=404, detail="Animal não encontrado")
    return animal


@router.put("/{animal_id}", response_model=schemas.AnimalResponse)
def atualizar_animal(animal_id: int, animal: schemas.AnimalUpdate, db: Session = Depends(get_db)):
    animal_atualizado = crud.animal.atualizar_animal(db, animal_id, animal)
    if not animal_atualizado:
        raise HTTPException(status_code=404, detail="Animal não encontrado")
    return animal_atualizado


@router.delete("/{animal_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_animal(animal_id: int, db: Session = Depends(get_db)):
    sucesso = crud.animal.deletar_animal(db, animal_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Animal não encontrado")