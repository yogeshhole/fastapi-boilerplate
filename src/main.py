from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from src.config import client, env, fastapi_config
from src.router import api_router

# import src.db.mongodb as database
app = FastAPI(**fastapi_config)


# @app.on_event("startup")
# async def startup():
   

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()

app.add_middleware(
    CORSMiddleware,
    allow_origins=env.CORS_ORIGINS,
    allow_methods=env.CORS_METHODS,
    allow_headers=env.CORS_HEADERS,
    allow_credentials=True,
)

app.include_router(api_router)
