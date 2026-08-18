from fastapi import FastAPI

app = FastAPI(
    title="Tuition Saas API",
    version="0.1.0",
    description="API for Tuition SaaS application",
)


@app.get("/health")
async def health_check():
    return {"status": "ok"}