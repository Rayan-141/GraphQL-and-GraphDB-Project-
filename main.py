from fastapi import FastAPI
from starlette_graphene import GraphQLApp
from db import seed_db
from schemas import schema

# Seed database on startup
seed_db()

app = FastAPI()

app.mount("/graphql", GraphQLApp(schema=schema, graphiql=True))
