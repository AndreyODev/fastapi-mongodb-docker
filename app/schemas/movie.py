from pydantic import BaseModel

class Movie(BaseModel):
    titulo: str
    ano: int
    genero: str
    diretor: str