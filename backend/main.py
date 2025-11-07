from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import bcrypt
import os

load_dotenv()

db_url = f"mysql+pymysql://{os.getenv('dbuser')}:{os.getenv('dbpassword')}@{os.getenv('dbhost')}:{os.getenv('dbport')}/{os.getenv('dbname')}"
engine = create_engine(db_url)
Session = sessionmaker(bind=engine)
db = Session()

app = FastAPI(title="Nigeria State Explorer", version="1.0.0")

origins = [
    "http://localhost:5173",
    "http://localhost:5174",
    "http://localhost:5175",
    "http://localhost:5176",
    "http://localhost:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

db.execute(text("""
CREATE TABLE IF NOT EXISTS user_info (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL
)
"""))

db.execute(text("""
CREATE TABLE IF NOT EXISTS states (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    capital VARCHAR(100) NOT NULL,
    region VARCHAR(50) NOT NULL,
    slogan VARCHAR(255),
    population BIGINT,
    landmarks TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
"""))
db.commit()

@app.get("/")
def home():
    return "Welcome to Nigeria State Explorer API"

class User(BaseModel):
    name: str
    email: str
    password: str

@app.post("/signup")
def sign_up(input: User):
    duplicate_query = text("SELECT * FROM user_info WHERE email = :email")
    existing = db.execute(duplicate_query, {"email": input.email}).fetchone()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(input.password.encode("utf-8"), salt)
    insert_query = text("INSERT INTO user_info (name, email, password) VALUES (:name, :email, :password)")
    db.execute(insert_query, {"name": input.name, "email": input.email, "password": hashed_password})
    db.commit()
    return {"message": "User created successfully", "data": {"name": input.name, "email": input.email}}

class UserLogin(BaseModel):
    email: str
    password: str

@app.post("/login")
def login(input: UserLogin):
    query = text("SELECT * FROM user_info WHERE email = :email")
    user = db.execute(query, {"email": input.email}).fetchone()
    if not user or not bcrypt.checkpw(input.password.encode("utf-8"), user.password.encode("utf-8")):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return {"message": "Login Successful!"}

@app.get("/products")
def get_products():
    query = text("SELECT id, name, category, price, quantity FROM products_table")
    result = db.execute(query).mappings().all()
    products = [{"id": r["id"], "name": r["name"], "category": r["category"], "price": float(r["price"]), "quantity": r["quantity"]} for r in result]
    return {"products": products}


@app.get("/states")
def get_states():
    query = text("SELECT id, name, capital, region, slogan, population, landmarks FROM states")
    result = db.execute(query).mappings().all()
    states = [{"id": r["id"], "name": r["name"], "capital": r["capital"], "region": r["region"], "slogan": r["slogan"], "population": r["population"], "landmarks": r["landmarks"]} for r in result]
    return {"states": states}
