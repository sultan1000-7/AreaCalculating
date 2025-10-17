from fastapi import FastAPI
from shapes.figures import Circle, Triangle

app = FastAPI()

@app.post("/circle-area")
def circle_area(data: dict):
    circle = Circle(data["radius"])
    return {"area": circle.area()}

@app.post("/triangle-area")
def triangle_area(data: dict):
    triangle = Triangle(data["a"], data["b"], data["c"])
    return {
        "area": triangle.area(),
        "is_right": triangle.is_right()
    }