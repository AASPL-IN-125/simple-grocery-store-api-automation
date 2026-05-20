
from src.contants.api_constants import GET_Cart, GET_status_url, headers, GET_All_Products, GET_Products_Query, GET_Single_Product, post_Create_Cart, post_Add_Item, Get_Cart_Items, patch_Update_Item_Quantity, put_Replace_Item, delete_Delete_Item
from src.utils.utils import get_request, post_request , put_request, patch_request, delete_request  
from src.helpers.payload_manager import Create_Cart_payload , update_item_payload, update_item_payload_2, replace_item_payload  
# from src.helpers.common_verifications import verify_status_code, verify_equal, verify_true, verify_in, verify_not_none  
# from src.resources.sample_test_data import

cartId = None
itemId = None
productId = None

# API_status
def test_API_status():
    response =get_request(GET_status_url, headers=headers)




# Products
def test_Products():
    response = get_request(GET_All_Products, headers=headers)
    
    response = get_request(GET_Products_Query, headers=headers)
    
    response = get_request(GET_Single_Product, headers=headers)

#cart
def test_create_cart():
    response = post_request(post_Create_Cart, headers=headers, payload=Create_Cart_payload)
    print(response.status_code)
    print(response.json())
    global cartId
    cartId = response.json()["cartId"]


def test_get_cart():
    print(GET_Cart)
    response = get_request(GET_Cart, headers=headers)
    print(response.status_code)
    print(response.json())
    # global productId
    # productId = response.json()["productId"]

def test_add_item():
    response = post_request(post_Add_Item.format(cart_id=cartId), headers=headers, payload={"productId": 4643})
    print(response.status_code)
    print(response.json())
    global itemId
    itemId = response.json()["itemId"]    

def test_get_cart_items():
    response = get_request(Get_Cart_Items.format(cart_id=cartId), headers=headers)
    print(response.status_code)
    print(response.json())   

def test_update_item_quantity():
    response = patch_request(patch_Update_Item_Quantity.format(cart_id=cartId, item_id=itemId), headers=headers, payload=update_item_payload)
    print(response.status_code)
    assert response.status_code == 204

def test_replace_item():
    response = put_request(put_Replace_Item.format(cart_id=cartId, item_id=itemId), headers=headers, payload=replace_item_payload)
    print(response.status_code)
    assert response.status_code == 204 

def test_delete_item():
    response = delete_request(delete_Delete_Item.format(cart_id=cartId, item_id=itemId), headers=headers)
    print(response.status_code)
    assert response.status_code == 204







