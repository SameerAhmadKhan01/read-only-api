from fastapi import FastAPI,Query,HTTPException
from models import MenuResponse
from models import MenuItem
from data import menu_items

app = FastAPI(
    title="My FastAPI Application",
    description="This is a sample read-only API for a kiosk.",
)

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI application!"}


@app.get("/menu", response_model=MenuResponse)
def get_menu(category: str = Query(default=None, description="Filter menu items by category")):
    if category:
        filtered_items = [item for item in menu_items if item["category"].lower() == category.lower()]
        if not filtered_items:
            raise HTTPException(status_code=404, detail=f"No menu items found for category '{category}'")
        return MenuResponse(count=len(filtered_items), data=filtered_items)
    return MenuResponse(count=len(menu_items), data=menu_items)


@app.get("/menu/{item_id}", response_model=MenuItem)
def get_menu_item(item_id: int):
    for item in menu_items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail=f"Menu item with id '{item_id}' not found")
