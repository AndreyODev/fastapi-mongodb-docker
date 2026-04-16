from fastapi import FastAPI
from routes.rotas import router

servidor = FastAPI()
servidor.include_router(router)

