from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "CAR Loan Bot backend is running"}
