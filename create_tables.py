from app.database import Base, engine
from app.models import Animal, RegistroClinico

Base.metadata.create_all(bind=engine)

print("Tabelas criadas com sucesso!")
