# Wildlife Veterinary Records API

A REST API for managing veterinary medical records of wildlife animals in rehabilitation, built with FastAPI, SQLAlchemy, and Pydantic v2.

## Why this project

Generic veterinary record systems are designed for domestic animals and don't capture fields that matter for wildlife rehabilitation: rescue location, conservation status (IUCN), expected return-to-nature date, and behavioral observations. This API models those needs directly.

## Features

- Full CRUD for animal records (species, IUCN conservation status, sex, weight, rescue and release data)
- Nested clinical records per animal (weight tracking, diet, behavior, medication history)
- Data validation with Pydantic v2
- Auto-generated interactive API documentation (Swagger UI)

## Tech stack

- **FastAPI** — web framework
- **SQLAlchemy** — ORM
- **Pydantic v2** — data validation
- **PostgreSQL** — database

## Project structure

    app/
    ├── models/       # SQLAlchemy database models
    ├── schemas/      # Pydantic request/response schemas
    ├── crud/         # Database operations
    ├── routers/      # API endpoints
    ├── database.py   # Database connection setup
    └── main.py       # Application entry point

## Running locally

Requires a PostgreSQL database running locally.

1. Create a `.env` file based on `.env.example` with your database credentials
2. Install dependencies and run:

    pip install -r requirements.txt
    python create_tables.py
    uvicorn app.main:app --reload

Then visit `http://127.0.0.1:8000/docs` for the interactive API documentation.

## Endpoints

| Method | Endpoint | Description |
|--------|----------|--------------|
| POST | `/animais/` | Create an animal record |
| GET | `/animais/` | List all animals |
| GET | `/animais/{id}` | Get a specific animal |
| PUT | `/animais/{id}` | Update an animal |
| DELETE | `/animais/{id}` | Delete an animal |
| POST | `/animais/{id}/registros/` | Create a clinical record |
| GET | `/animais/{id}/registros/` | List clinical records for an animal |

## Example request

**POST** `/animais/`

    {
      "especie": "Bradypus variegatus",
      "nome_popular": "Preguiça-comum",
      "status_conservacao": "LC",
      "sexo": "FEMEA",
      "peso_atual_kg": 4.2,
      "data_retorno_esperada": "2026-10-01",
      "local_resgate": "Rodovia SP-127, km 45",
      "data_resgate": "2026-07-15",
      "data_soltura": null
    }

Response (201 Created):

    {
      "id": 1,
      "especie": "Bradypus variegatus",
      "nome_popular": "Preguiça-comum",
      "status_conservacao": "LC",
      "sexo": "FEMEA",
      "peso_atual_kg": 4.2,
      "data_retorno_esperada": "2026-10-01",
      "local_resgate": "Rodovia SP-127, km 45",
      "data_resgate": "2026-07-15",
      "data_soltura": null
    }

## Next steps

- [x] Migrate database from SQLite to PostgreSQL for production
- [ ] Add authentication (JWT)
- [ ] Add automated tests (pytest)
- [ ] Separate rescue/release data into its own table
- [ ] Add pagination metadata to list endpoints

## Author

Ana Laura Cândido — [GitHub](https://github.com/a-candido) · [LinkedIn](https://www.linkedin.com/in/analauracandido)