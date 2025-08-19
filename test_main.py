from fastapi.testclient import TestClient
from main import app

# Create a test client
client = TestClient(app)

def test_read_root():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert data["status"] == "running"

def test_health_check():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

def test_get_items():
    """Test getting all items"""
    response = client.get("/items/")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data

def test_get_item():
    """Test getting a specific item"""
    response = client.get("/items/0")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "price" in data

def test_create_item():
    """Test creating a new item"""
    new_item = {
        "name": "Test Item",
        "description": "A test item",
        "price": 99.99,
        "is_available": True
    }
    response = client.post("/items/", json=new_item)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == new_item["name"]
    assert data["price"] == new_item["price"]

def test_get_nonexistent_item():
    """Test getting an item that doesn't exist"""
    response = client.get("/items/999")
    assert response.status_code == 404

def test_get_users():
    """Test getting all users"""
    response = client.get("/users/")
    assert response.status_code == 200
    data = response.json()
    assert "users" in data
    assert "total" in data

if __name__ == "__main__":
    # Run basic tests
    print("Running FastAPI tests...")
    
    try:
        test_read_root()
        print("✅ Root endpoint test passed")
        
        test_health_check()
        print("✅ Health check test passed")
        
        test_get_items()
        print("✅ Get items test passed")
        
        test_get_item()
        print("✅ Get specific item test passed")
        
        test_create_item()
        print("✅ Create item test passed")
        
        test_get_nonexistent_item()
        print("✅ Error handling test passed")
        
        test_get_users()
        print("✅ Get users test passed")
        
        print("\n🎉 All tests passed!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
