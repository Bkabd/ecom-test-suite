import requests

def test_fetch_fake_store_products():
    url = "https://fakestoreapi.com/products"
    res = requests.get(url, timeout=10)
    assert res.status_code == 200
    data = res.json()
    assert isinstance(data, list)
    assert len(data) > 0
    first = data[0]
    assert "title" in first and "price" in first

def test_fetch_single_product():
    url = "https://fakestoreapi.com/products/1"
    res = requests.get(url, timeout=10)
    assert res.status_code == 200
    data = res.json()
    assert data["id"] == 1
