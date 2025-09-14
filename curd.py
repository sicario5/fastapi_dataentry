from fastapi import Depends , FastAPI
from fastapi.middleware.cors import CORSMiddleware
from model import Product
from database import SessionLocal,engine
import database_model
from sqlalchemy.orm import Session


app=FastAPI()
database_model.Base.metadata.create_all(bind=engine)

#cors issue
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001"],
    allow_methods=['*']
)


#one time db session then close it for all code
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


product=[
    Product(id=1,name="phone",description="budget_phone",price=99.5,quantity=10),
    Product(id=3,name="laptop",description="budget_alptop",price=199.5,quantity=10),
]

def init_db():
    db=SessionLocal()

    count=db.query(database_model.Product).count 
    if count==0:
        for products in product:
            db.add(database_model.Product(**products.model_dump())) # ** gives you unpack of dict i mean key value pair and model.dump() makes it dict

        db.commit()
    
init_db()


#read all files


@app.get("/products")
def all_product(db:Session=Depends(get_db)):
    db_products =db.query(database_model.Product).all()
    return db_products


#read files match with the id
@app.get("/products/{id}")

def all_product(id:int , db:Session=Depends(get_db)):
    db_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
    if db_product:
        return db_product
    return f"not avaiable on this {id}th id"

#create

@app.post("/products")

def add_data(products:Product , db:Session=Depends(get_db)):
    db.add(database_model.Product(**products.model_dump()))
    #product.append(products)
    db.commit()
    return product


#update

@app.put("/products/{id}")

def update(id:int,products:Product , db:Session=Depends(get_db)):
    db_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
    if db_product:
        db_product.price=products.price
        db_product.name=products.name
        db_product.description=products.description
        db.commit()
        return f"product of this {id} updated"
    return f"no update no product match with given id{id}"


#delete
@app.delete("/products/{id}")
def delete_data(id:int , db:Session=Depends(get_db)):
    db_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
    if db_product:
            db.delete(db_product)
            db.commit()
            return f"data delete with given id {id}"
    return f"data not found on this id {id}, so not delete"

