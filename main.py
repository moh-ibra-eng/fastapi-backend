from fastapi import FastAPI
from routes.investigate import router

app = FastAPI(
    title="OpsLens AI"
)

app.include_router(router)

@app.get("/")
def home():
    return {
    "message": "Investigation Started"
}