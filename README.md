# FastAPI Learning Application

This is a simple FastAPI application designed to help you learn the framework. It includes various examples of common FastAPI features and patterns.

## Features Demonstrated

- **Basic FastAPI setup** with app configuration
- **Pydantic models** for data validation
- **HTTP methods**: GET, POST, PUT, DELETE
- **Path parameters** and **query parameters**
- **Error handling** with HTTPException
- **Response models** and automatic documentation
- **Startup events** for initialization
- **Type hints** and validation

## Installation

1. Make sure you have Python 3.7+ installed
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

### Method 1: Using uvicorn directly
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Method 2: Using the main.py file
```bash
python main.py
```

The application will start on `http://localhost:8000`

## API Documentation

Once the server is running, you can access:

- **Interactive API docs (Swagger UI)**: http://localhost:8000/docs
- **Alternative API docs (ReDoc)**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## Available Endpoints

### Basic Endpoints
- `GET /` - Welcome message
- `GET /health` - Health check

### Items Management
- `GET /items/` - Get all items (with query parameters)
- `GET /items/{item_id}` - Get specific item by ID
- `POST /items/` - Create new item
- `PUT /items/{item_id}` - Update existing item
- `DELETE /items/{item_id}` - Delete item

### Users Management
- `GET /users/` - Get all users
- `POST /users/` - Create new user
- `GET /users/{username}/items/{item_id}` - Get user and item combination

## books2: UI + CRUD Demo

An additional demo app with a modern UI for managing books.

Run:
```bash
uvicorn books2:app --reload
```
Open:
- UI: http://localhost:8000
- API: 
  - GET `/books`
  - GET `/books/{id}`
  - POST `/create_book` (201 Created)
  - PUT `/books/{id}` (200 OK)
  - PATCH `/books/{id}` (200 OK)
  - DELETE `/books/{id}` (204 No Content)

The UI lives at `templates/books2.html` and uses Bootstrap + fetch to call the endpoints.

## Example Usage

### 1. Get all items
```bash
curl http://localhost:8000/items/
```

### 2. Get items with query parameters
```bash
curl "http://localhost:8000/items/?skip=0&limit=2&available_only=true"
```

### 3. Create a new item
```bash
curl -X POST "http://localhost:8000/items/" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "New Item",
       "description": "A new item for testing",
       "price": 49.99,
       "is_available": true
     }'
```

### 4. Get a specific item
```bash
curl http://localhost:8000/items/0
```

### 5. Update an item
```bash
curl -X PUT "http://localhost:8000/items/0" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Updated Laptop",
       "description": "Updated description",
       "price": 1099.99,
       "is_available": true
     }'
```

### 6. Delete an item
```bash
curl -X DELETE http://localhost:8000/items/1
```

## Key FastAPI Concepts Demonstrated

### 1. **FastAPI Instance**
```python
app = FastAPI(
    title="My Learning FastAPI App",
    description="A simple FastAPI application for learning purposes",
    version="1.0.0"
)
```

### 2. **Pydantic Models**
```python
class Item(BaseModel):
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    price: float
    is_available: bool = True
```

### 3. **Path Parameters**
```python
@app.get("/items/{item_id}")
async def get_item(item_id: int = Path(..., description="The ID of the item to get")):
```

### 4. **Query Parameters**
```python
@app.get("/items/")
async def get_items(
    skip: int = Query(0, description="Number of items to skip"),
    limit: int = Query(10, description="Maximum number of items to return")
):
```

### 5. **Request Body**
```python
@app.post("/items/", response_model=Item)
async def create_item(item: Item):
```

### 6. **Error Handling**
```python
if item_id >= len(items_db):
    raise HTTPException(status_code=404, detail="Item not found")
```

### 7. **Startup Events**
```python
@app.on_event("startup")
async def startup_event():
    # Initialize sample data
```

## Learning Path

1. **Start with the basics**: Run the app and explore the `/docs` endpoint
2. **Try the endpoints**: Use curl or the interactive docs to test each endpoint
3. **Understand the code**: Read through `main.py` and understand each concept
4. **Modify and experiment**: Try adding new endpoints or modifying existing ones
5. **Add features**: Implement authentication, database integration, or new endpoints

## Next Steps

Once you're comfortable with this basic example, you can explore:

- **Database integration** with SQLAlchemy
- **Authentication and authorization**
- **File uploads**
- **Background tasks**
- **WebSocket support**
- **Dependency injection**
- **Middleware**
- **Testing with pytest**

## Troubleshooting

- **Port already in use**: Change the port in the uvicorn command or main.py
- **Import errors**: Make sure all dependencies are installed
- **Type errors**: Ensure you're using Python 3.7+ with proper type hints

Happy learning! 🚀
