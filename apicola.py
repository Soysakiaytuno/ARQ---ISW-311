from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Any

app = FastAPI()

# Representación simple de nuestra cola en memoria
cola_datos = []

class Elemento(BaseModel):
    dato: Any

@app.get("/")
def home():
    return {"mensaje": "API de Colas activa. Usa /cola para interactuar."}

@app.post("/enqueue")
def agregar_a_cola(item: Elemento):
    """Agrega un elemento al final de la cola."""
    cola_datos.append(item.dato)
    return {"mensaje": "Elemento agregado", "cola_actual": cola_datos}

@app.get("/cola")
def ver_cola():
    """Devuelve el estado actual de la cola."""
    return {"cola": cola_datos, "tamaño": len(cola_datos)}

@app.post("/dequeue")
def procesar_cola():
    """Elimina y devuelve el primer elemento (el más antiguo)."""
    if not cola_datos:
        return {"error": "La cola está vacía"}
    
    elemento_procesado = cola_datos.pop(0) # FIFO: El primero en entrar es el primero en salir
    return {
        "elemento_procesado": elemento_procesado,
        "cola_restante": cola_datos
    }