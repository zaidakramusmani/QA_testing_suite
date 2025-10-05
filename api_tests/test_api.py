import requests

BASE_URL = "https://fakestoreapi.com"

def test_get_products():
    response = requests.get(f"{BASE_URL}/products")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert "title" in data[0]

def test_add_product():
    payload = {
        "title": "Test Product",
        "price": 13.5,
        "description": "Test description",
        "category": "electronics",
        "image": "https://i.pravatar.cc"
    }
    response = requests.post(f"{BASE_URL}/products", json=payload)
    assert response.status_code in [200, 201]
    data = response.json()
    assert data["title"] == "Test Product"
