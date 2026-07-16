from fastapi import FastAPI
from app.routers import animal, registro_clinico

app = FastAPI(
    title="Prontuário Veterinário - Fauna Silvestre",
    description="API para gestão de prontuário de animais silvestres em recuperação",
    version="1.0.0",
)

app.include_router(animal.router)
app.include_router(registro_clinico.router)


@app.get("/")
def root():
    return {"mensagem": "API Prontuário Veterinário - Fauna Silvestre"}