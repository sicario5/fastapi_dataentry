from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from mongo_model import Product
from mongo_database import products_collection
from bson import ObjectId

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001"],
    allow_methods=["*"]
)

# Helper function to convert ObjectId to string
def serialize_product(product) -> dict:
    return {
        "id": str(product["_id"]),
        "name": product["name"],
        "description": product.get("description", ""),
        "price": product["price"],
        "quantity": product["quantity"],
    }

# Initialize with some sample data if empty
@app.on_event("startup")
async def init_db():
    count = await products_collection.count_documents({})
    if count == 0:
        sample_products = [
            {"name": "phone", "description": "budget_phone", "price": 99.5, "quantity": 10},
            {"name": "laptop", "description": "budget_laptop", "price": 199.5, "quantity": 10},
        ]
        result = await products_collection.insert_many(sample_products)
        print("Inserted ids:", result.inserted_ids)

# Get all products
@app.get("/products")
async def get_all_products():
    products = []
    cursor = products_collection.find()
    async for document in cursor:
        products.append(serialize_product(document))
    return products

# Get a product by ID
@app.get("/products/{id}")
async def get_product_by_id(id: str):
    product = await products_collection.find_one({"_id": ObjectId(id)})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return serialize_product(product)

# Create a new product
@app.post("/products")
async def create_product(product: Product):
    product_dict = product.dict(exclude={"id"})
    result = await products_collection.insert_one(product_dict)
    new_product = await products_collection.find_one({"_id": result.inserted_id})
    return serialize_product(new_product)

# Update an existing product
@app.put("/products/{id}")
async def update_product(id: str, product: Product):
    product_dict = product.dict(exclude={"id"})
    result = await products_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": product_dict}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")
    updated_product = await products_collection.find_one({"_id": ObjectId(id)})
    return serialize_product(updated_product)

# Delete a product
@app.delete("/products/{id}")
async def delete_product(id: str):
    result = await products_collection.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"detail": f"Product with id {id} deleted"}
