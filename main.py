# main.py
from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import Dict
from packing import find_best_layout

app = FastAPI()

class Dimensions(BaseModel):
    length: float
    width: float
    height: float

class LayoutRequest(BaseModel):
    product: Dimensions
    carton: Dimensions

@app.post("/calculate_layout")
async def calculate_layout(data: LayoutRequest):
    result = find_best_layout(data.product, data.carton)
    return result
