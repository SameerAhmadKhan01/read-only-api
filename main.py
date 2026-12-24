from fastapi import FastAPI

app = FastAPI(
    title="My FastAPI Application",
    description="This is a sample read-only API for a kiosk.",
)

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI application!"}