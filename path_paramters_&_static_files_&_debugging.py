from fastapi import FastAPI, status
from fastapi.exceptions import HTTPException
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="Test Fast api",
    summary="Documenntation of fastapi",
    contact={"name": "Hazem Gamal", "email": "hazem.ml.eng@gmail.com"},
    version="1.0.0",
)


coffes = [
    {"id": 1, "type": "coffe one"},
    {"id": 2, "type": "coffe two"},
    {"id": 3, "type": "coffe three"},
]

app.mount("/static", StaticFiles(directory="assets"), name="assets")


@app.get("/", status_code=status.HTTP_200_OK)
def get_main_page():
    return {"message": "hello"}


@app.get("/coffes/{id}", status_code=status.HTTP_200_OK)
def get_coffe(id: int):
    for c in coffes:
        if c["id"] == id:
            return c
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="coffe not found")
