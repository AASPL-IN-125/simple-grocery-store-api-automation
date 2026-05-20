base_url = "https://simple-grocery-store-api.glitch.me"
GET_status_url = f"{base_url}/status"
GET_All_Products = f"{base_url}/products"
GET_Products_Query = f"{base_url}/products?category=coffee&results=2"
GET_Single_Product = f"{base_url}/products/{{product_id}}"

# cart
post_Create_Cart = f"{base_url}/carts"
GET_Cart = f"{base_url}/carts/vo4OWfdpZXxF3crIuMJUx"
post_Add_Item = f"{base_url}/carts/{{cart_id}}/items"
Get_Cart_Items = f"{base_url}/carts/{{cart_id}}/items"
patch_Update_Item_Quantity = f"{base_url}/carts/{{cart_id}}/items/{{item_id}}"
put_Replace_Item = f"{base_url}/carts/{{cart_id}}/items/{{item_id}}"
delete_Delete_Item = f"{base_url}/carts/{{cart_id}}/items/{{item_id}}"


# API Client
Register_Client_url = f"{base_url}/api-clients"






headers = {
  'Content-Type': 'application/json' }

