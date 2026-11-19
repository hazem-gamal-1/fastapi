from fastapi import FastAPI, status

app = FastAPI(
    title="Test Fast api",
    summary="Documenntation of fastapi",
    contact={"name": "Hazem Gamal", "email": "hazem.ml.eng@gmail.com"},
    version="1.0.0"
)


@app.get("/", status_code=status.HTTP_200_OK)
def get_main_page():
    return {"message": "hello"}
