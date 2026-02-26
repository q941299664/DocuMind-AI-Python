from fastapi import FastAPI
import uvicorn

app = FastAPI(
    title="DocuMind AI Python Service",
    description="AI Service for Document Processing, Vectorization and RAG",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {"message": "DocuMind AI Python Service is running"}

@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
