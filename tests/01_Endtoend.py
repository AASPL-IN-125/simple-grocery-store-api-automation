import requests
import json

# Base URL
baseUrl = "https://simple-grocery-store-api.glitch.me"


payload = {}
headers = {'Content-Type': 'application/json'}

# Global variables
cartId = None
itemId = None

# Sample product IDs
product_ids = [1225, 1709, 1710, 2177]


#API status

response = requests.get(f"{baseUrl}/status", headers=headers,data=payload)
print(response.text)

# Products

response = requests.get(f"{baseUrl}/products", headers=headers, data=payload)
print(response.text)

response = requests.get(f"{baseUrl}/products?category=coffee&results=2", headers=headers, data=payload)
print(response.text)


response = requests.get(f"{baseUrl}/products/4643", headers=headers, data=payload)
print(response.text)


# 1. Create Cart

create_cart_url = f"{baseUrl}/carts"
response = requests.post(create_cart_url, json={}, headers=headers)
print(f"URL: {create_cart_url}")
print(f"Status Code: {response.status_code}")
data = response.json()
print(json.dumps(data, indent=4))

cartId = data["cartId"]   # store cartId


# 2. Get Cart

get_cart_url = f"{baseUrl}/carts/{cartId}"
response = requests.get(get_cart_url, headers=headers)
print(f"URL: {get_cart_url}")
print(f"Status Code: {response.status_code}")
print(json.dumps(response.json(), indent=4))

# 3. Add Item

add_item_url = f"{baseUrl}/carts/{cartId}/items"
payload = {"productId": product_ids[0]}   # using first product ID
response = requests.post(add_item_url, json=payload, headers=headers)
print(f"URL: {add_item_url}")
print(f"Status Code: {response.status_code}")
data = response.json()
print(json.dumps(data, indent=4))

itemId = data["itemId"]   # store itemId


# 4. Get Cart Items

get_items_url = f"{baseUrl}/carts/{cartId}/items"
response = requests.get(get_items_url, headers=headers)
print(f"URL: {get_items_url}")
print(f"Status Code: {response.status_code}")
print(json.dumps(response.json(), indent=4))

# 5. Update Item Quantity (PATCH)

update_url = f"{baseUrl}/carts/{cartId}/items/{itemId}"
payload = {"quantity": 2}
response = requests.patch(update_url, json=payload, headers=headers)
print(f"URL: {update_url}")
print(f"Status Code: {response.status_code}")
print(response.text)


# 6. Replace Item (PUT)

replace_url = f"{baseUrl}/carts/{cartId}/items/{itemId}"
payload = {
    "productId": product_ids[1],
    "quantity": 3
}
response = requests.put(replace_url, json=payload, headers=headers)
print(f"URL: {replace_url}")
print(f"Status Code: {response.status_code}")
print(response.text)


# 7. Delete Item

delete_url = f"{baseUrl}/carts/{cartId}/items/{itemId}"
response = requests.delete(delete_url, headers=headers)
print(f"URL: {delete_url}")
print(f"Status Code: {response.status_code}")
print(response.text)