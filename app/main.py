from fastapi import FastAPI
from app.routes.tasks import router as tasks_router

app = FastAPI()

@app.get("/health")
def health_check():
	return {"status":"ok"}

app.include_router(tasks_router)
