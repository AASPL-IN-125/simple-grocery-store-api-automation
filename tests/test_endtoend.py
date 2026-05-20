import requests
import json
import pytest

# Base URL
baseUrl = "https://simple-grocery-store-api.glitch.me"
headers = {'Content-Type': 'application/json'}

# Global variables
cartId = None
itemId = None

# Sample product IDs
product_ids = [1225, 1709, 1710, 2177]


def test_01_create_cart():
    global cartId

    print("\n--- Create Cart ---")
    url = f"{baseUrl}/carts"

    response = requests.post(url, json={}, headers=headers)
    print(f"URL: {url}")
    print(f"Status Code: {response.status_code}")

    data = response.json()
    print(json.dumps(data, indent=4))

    assert response.status_code == 201
    assert "cartId" in data

    cartId = data["cartId"]


def test_02_get_cart():
    print("\n--- Get Cart ---")
    url = f"{baseUrl}/carts/{cartId}"

    response = requests.get(url, headers=headers)
    print(f"URL: {url}")
    print(f"Status Code: {response.status_code}")

    print(json.dumps(response.json(), indent=4))

    assert response.status_code == 200


def test_03_add_item():
    global itemId

    print("\n--- Add Item ---")
    url = f"{baseUrl}/carts/{cartId}/items"
    payload = {"productId": product_ids[0]}

    response = requests.post(url, json=payload, headers=headers)
    print(f"URL: {url}")
    print(f"Status Code: {response.status_code}")

    data = response.json()
    print(json.dumps(data, indent=4))

    assert response.status_code == 201
    assert "itemId" in data

    itemId = data["itemId"]


def test_04_get_cart_items():
    print("\n--- Get Cart Items ---")
    url = f"{baseUrl}/carts/{cartId}/items"

    response = requests.get(url, headers=headers)
    print(f"URL: {url}")
    print(f"Status Code: {response.status_code}")

    print(json.dumps(response.json(), indent=4))

    assert response.status_code == 200


def test_05_update_item():
    print("\n--- Update Item Quantity ---")
    url = f"{baseUrl}/carts/{cartId}/items/{itemId}"
    payload = {"quantity": 2}

    response = requests.patch(url, json=payload, headers=headers)
    print(f"URL: {url}")
    print(f"Status Code: {response.status_code}")

    print(response.text)

    assert response.status_code == 204


def test_06_replace_item():
    print("\n--- Replace Item ---")
    url = f"{baseUrl}/carts/{cartId}/items/{itemId}"
    payload = {
        "productId": product_ids[1],
        "quantity": 3
    }

    response = requests.put(url, json=payload, headers=headers)
    print(f"URL: {url}")
    print(f"Status Code: {response.status_code}")

    print(response.text)

    assert response.status_code == 204


def test_07_delete_item():
    print("\n--- Delete Item ---")
    url = f"{baseUrl}/carts/{cartId}/items/{itemId}"

    response = requests.delete(url, headers=headers)
    print(f"URL: {url}")
    print(f"Status Code: {response.status_code}")

    print(response.text)

    assert response.status_code == 204