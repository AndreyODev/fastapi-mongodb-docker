from fastapi import APIRouter

from schemas.movie import Movie
from servicos.servicos import *

router = APIRouter()

@router.post("/movie")
def create_movie(movie: Movie): # objeto
    return create_movie_servicos(movie)

@router.get("/movie")
def listar_movie():
    return listar_movie_servicos()

@router.put("/movie/{movie_id}")
def atualizar_movie(movie_id: str, movie: Movie):
    return atualizar_movie_servicos(movie_id, movie)

@router.delete("/movie/{movie_id}")
def delete_movie(movie_id: str):
    return delete_movie_servicos(movie_id)