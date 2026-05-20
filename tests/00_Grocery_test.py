import pytest 
import json
import logging

# logging.basicConfig(level=logging.INFO) 
logger = logging.getLogger(__name__)



from src.contants.api_constants import GET_status_url, GET_All_Products, GET_Products_Query, GET_Single_Product, post_Create_Cart, GET_Cart, post_Add_Item, Get_Cart_Items, patch_Update_Item_Quantity, put_Replace_Item, delete_Delete_Item, headers,Get_Cart_Items
from src.utils.utils import get_request, post_request , put_request, patch_request, delete_request 
from src.helpers.payload_manager import Create_Cart_payload , update_item_payload, update_item_payload_2, replace_item_payload, register_client_payload
from src.helpers.common_verifications import verify_status_code, verify_equal, verify_true, verify_in, verify_not_none  
# from src.resources.sample_test_data import cart_id



# API Status
# @pytest.mark.grp1
def test_get_status_code():
    response = get_request(GET_status_url, headers)
    data = response.json()
    # logging.info(f"get status code response: {response.json()}")
    logger.info("Response:\n" + json.dumps(data, indent=4))

    verify_status_code(response.status_code, 200)
    verify_not_none(data)
    verify_in("status", data)
    verify_equal(data["status"], "UP") 
    


# Products
def test_GET_All_Products_code():
    response = get_request(GET_All_Products, headers)
    data = response.json()
    logger.info("Response:\n" + json.dumps(data, indent=4))

    # Basic checks
    verify_status_code(response.status_code, 200)
    verify_not_none(data)

    # Validate each product
    for item in data:
        verify_in("id", item)
        verify_in("category", item)
        verify_in("name", item)
        verify_in("inStock", item)

def test_GET_Products_Query_code():
    response = get_request(GET_Products_Query, headers)
    data = response.json()
    logger.info("Response:\n" + json.dumps(data, indent=4))

    for item in data:
        #  Verify required keys exist
        verify_in("id", item)
        verify_in("category", item)
        verify_in("name", item)
        verify_in("inStock", item)

        # Verify data types
        verify_true(isinstance(item["id"], int), "id is not integer")
        verify_true(isinstance(item["category"], str), "category is not string")
        verify_true(isinstance(item["name"], str), "name is not string")
        verify_true(isinstance(item["inStock"], bool), "inStock is not boolean")
# ...............................................................................................

@pytest.fixture
def product_id():
    response = get_request(GET_Products_Query, headers)
    data = response.json()

    return data[0]["id"]           

# ..................................................


def test_GET_Single_Product_code(product_id):
    endpoint = GET_Single_Product.format(product_id=product_id)
    response = get_request(endpoint, headers)
    data = response.json()

    assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
    logger.info(f"get single product response: {response.json()}")


    # keys check
    verify_in("id", data)
    verify_in("category", data)
    verify_in("name", data)
    verify_in("price", data)
    verify_in("inStock", data)

    # basic value checks
    verify_true(data["id"] > 0, "Invalid id")
    verify_equal(data["category"], "coffee")
    verify_true(data["price"] > 0, "Invalid price")
    verify_true(isinstance(data["inStock"], bool), "inStock not boolean")

# ...............................................................................................

# Create Cart




def test_post_Create_Cart_code():
    response = post_request(post_Create_Cart, Create_Cart_payload, headers)
    data = response.json()
    logger.info("Response:\n" + json.dumps(data, indent=4))

# Common Verifications
    verify_status_code(response.status_code, 201)
    verify_not_none(data)

    verify_in("created", data)
    verify_in("cartId", data)

    verify_equal(data["created"], True)
    verify_not_none(data["cartId"])

    #  Save cartId (GLOBAL for next tests)
    # global cart_id
    # cart_id = data["cartId"]

    # logger.info(f"Saved cart_id: {cart_id}")


# ..................................................
@pytest.fixture
def cart_id():
    response = post_request(post_Create_Cart, Create_Cart_payload, headers)
    data = response.json()

    verify_status_code(response.status_code, 201)
    verify_in("cartId", data)

    return data["cartId"]

# @pytest.fixture
# def cart_id():
#     response = post_request(post_Create_Cart, Create_Cart_payload, headers)
#     cid = response.json()["cartId"]
#     print("Fixture Cart ID:", cid)
#     print("Test Cart ID:", cart_id)
#     return cid



def test_post_Create_Cart_code_again (cart_id):
    verify_not_none(cart_id)
    print(f"Cart created: {cart_id}")    

# ..................................................    

def test_get_Cart(cart_id):
    endpoint = GET_Cart.format(cart_id=cart_id)
    response = get_request(endpoint, headers)
    data = response.json()
    logger.info("Response:\n" + json.dumps(data, indent=4))
    print(cart_id)



    verify_status_code(response.status_code, 200)
    verify_not_none(data)

    verify_in("created", data)
    verify_in("items", data)

    # Correct validations
    verify_true(isinstance(data["items"], list))
    verify_true(len(data["items"]) == 1, "Cart should be empty initially")


# def test_get_Cart_Items(cart_id):
#     endpoint = Get_Cart_Items.format(cart_id=cart_id)
#     response = get_request(endpoint, headers)
#     data = response.json()
#     print(data)
    # logger.info("Response:\n" + json.dumps(data, indent=4))j

    # verify_status_code(response.status_code, 200)
    # verify_not_none(data)


# def test_post_add_item(cart_id):