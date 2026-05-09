from fastapi import FastAPI, Path, Query
from pydantic import BaseModel, Field
from typing import Annotated, Optional
from enum import Enum

app = FastAPI(title="Libreria API Demo")

class Categoria(str, Enum):
    fantascienza = "fantascienza"
    gialli = "gialli"
    tecnologia = "tecnologia"


class Libro(BaseModel):
    titolo: str = Field(default="Il Signore degli Anelli", examples=["Il codice da Vinci"])
    autore: str = Field(default="J.R.R. Tolkien", examples=["Dan Brown"])
    prezzo: float = Field(default=19.90, gt=0, examples=[25.50])
    disponibile: bool = Field(default=True)
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "titolo": "FastAPI per Principianti",
                "autore": "Mario Rossi",
                "prezzo": 29.99,
                "disponibile": True
            }
        }
    }

database_libri = [
    {"id": 1, "titolo": "1984", "autore": "George Orwell", "categoria": "fantascienza"},
    {"id": 2, "titolo": "Sherlock Holmes", "autore": "Arthur Conan Doyle", "categoria": "gialli"},
    {"id": 3, "titolo": "Clean Code", "autore": "Robert C. Martin", "categoria": "tecnologia"}
]

@app.get("/")
async def root():
    return {"status": "Online", "messaggio": "Benvenuto nel database della libreria"}

@app.get("/libri/")
async def lista_libri(
    skip: int = 0, 
    limit: int = 10,
    categoria: Optional[Categoria] = None
):
    return {"risultati": database_libri[skip : skip + limit], "filtro_categoria": categoria}

@app.get("/libri/{libro_id}")
async def dettaglio_libro(
    libro_id: Annotated[int, Path(title="ID del libro da cercare", ge=1, examples=[1])]
):
    libro = next((item for item in database_libri if item["id"] == libro_id), None)
    return {"libro_trovato": libro} if libro else {"errore": "Libro non trovato"}

@app.post("/aggiungi-libro/")
async def aggiungi_libro(nuovo_libro: Libro):
    return {
        "messaggio": "Libro aggiunto (simulazione)",
        "dati_ricevuti": nuovo_libro
    }
    
    
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)