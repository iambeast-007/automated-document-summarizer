from fastapi import FastAPI
from routes.summary import router as summary_router

app = FastAPI()

app.include_router(summary_router)

@app.get("/")
def health_check():
    
    return{
        "status": "backend is running"
    }