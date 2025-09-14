from fastapi import FastAPI
from config import settings

app = FastAPI(title = settings.Project_Title,version = Project_Title.Project_Version)

@app.get("/")
def hello():
    return {"msg":"Hello FastAPI"}