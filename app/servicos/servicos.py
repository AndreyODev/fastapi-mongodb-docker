from repositories.repositories import *
from repositories.repositories import *
from bson import ObjectId

def create_movie_servicos(movie):
    result = create_movie_repositorio(movie.model_dump()) # dicionário

def formatar_movie(movie):
    movie["_id"] = str(movie["_id"])
    return movie

def listar_movie_servicos():
    movies = listar_movie_repositorio()
    lista = []

    for movie in movies:
        lista.append(formatar_movie(movie))

    return lista
    
def atualizar_movie_servicos(movie_id, movie):
    try:
       atualizar_movie_repositorio(movie_id, movie.model_dump())
       return {"Message": "Movie updated"}
    except:
        return {"Error"}
    
def delete_movie_servicos(movie_id):
    try: 
        remover_movie_repositorio(movie_id)
        return {"Message": "Movie removed"}
    except:
        return {"Error"}