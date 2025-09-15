from fastapi import FastAPI

app = FastAPI()

@app.get("/validar-correo/{correo}")
def validar_correo(correo: str):
    if "@" in correo and "." in correo:
        return {"correo": correo, "valido": True}
    return {"correo": correo, "valido": False}