from database.db import * 
from bson import ObjectId

def create_movie_repositorio(movie_dict):
    return collection.insert_one(movie_dict)

def listar_movie_repositorio():
    return collection.find()

def atualizar_movie_repositorio(movie_id, movie_dict):
    return collection.update_one({"_id": ObjectId(movie_id)}, {"$set": movie_dict})

def remover_movie_repositorio(movie_id):
    return collection.delete_one({"_id": ObjectId(movie_id)})