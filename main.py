from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Welcome to the REST service!"}


@app.get("/health")
def read_health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/version")
def get_version() -> dict[str, str]:
    return {"version": "0.1.0"}
@app.get("/items")
def get_items() -> list[dict[str, int | str]]:
    return [{"id": 1, "name": "Item 1"}]


@app.get("/items/{item_id}")
def get_item(item_id: int) -> dict[str, int | str]:
    return {"id": item_id, "name": f"Item {item_id}"}



@app.get("/info")
def get_info() -> dict[str, str]:
    return {"service": "lab2-rest-service"}