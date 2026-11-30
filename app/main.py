from fastapi import FastAPI

app = FastAPI(
    title="Ticket Booking System",
    description="A distributed movie ticket booking backend",
    version="0.1.0",
)

@app.get("/health")
def health_check():
    return {"status": "healthy"}