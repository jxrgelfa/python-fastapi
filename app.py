from fastapi import FastAPI, Body, Path, Query
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    edad: int

app = FastAPI()

app.title = "Mi primera API"
app.summary = "Todavia no hace nada"
app.version = "0.0"

articulos = [
    {"id":1, "nombre":"serrucho", "precio":10000, 'activo':True},
    {"id":2, "nombre":"Martillo", "precio":5000, 'activo':True},
    {"id":3, "nombre":"Taladro", "precio":50000, 'activo':True},
]

@app.get("/articulos") #Obtiene todo
async def get_articulos():
    return articulos

@app.get("/articulo/{id}") #Obtiene por id
async def get_articulo_by_id(id: int):
    for articulo in articulos:
        if articulo["id"] == id:
            return articulo
    return {"status":"Not found"}

@app.delete("/articulos/{id}")
async def delete_articulo_by_id(id: int, logico: bool = Query(description="True si es borrado logico")):
    for articulo in articulos:
        if articulo["id"] == id:
            if logico: # Si logico es true
                articulo["activo"] = False
            else:
                articulos.remove(articulo)
                return articulos
    return {"status":"Not found"}


@app.post("/articulos")
async def add_articulo(id: int = Body(), nombre: str = Body(), precio: int = Body()):

    articulo_new = {
        "id" : id,
        "nombre" : nombre,
        "precio" : precio
    }
    articulos.append(articulo_new)
    return articulos

@app.put("/articulos/{id}") # ?activo=true activo = bool
async def editar_articulo(id: int = Path(gt=0, description = "ID a colocar"),
                           nombre: str = Body(), 
                           precio: int = Body()):
    for articulo in articulos:
        if articulo["id"] == id:
            articulo["nombre"] = nombre
            articulo["precio"] = precio
            return articulo
        return {"status":"Not found"}
        









# @app.get("/")
# async def root():
#     return {"Hola":"mundo"}

# @app.get("/saludo/{user}") #Parametro de Ruta
# async def usuario(user: str):
#     return (f'Hola {user}')

# @app.get("/saludo") #Parametro de QUERY
# async def usuario(user: str):
#     return (f'Hola {user}')



# @app.post('/items/')
# async def crear_items(item: Item):
#     return {item}




