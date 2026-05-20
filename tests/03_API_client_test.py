import pytest 
import requests
import json
import html
import logging

logging.basicConfig(level=logging.INFO) 

from src.contants.api_constants import Register_Client_url, headers
from src.utils.utils import get_request, post_request , put_request, patch_request, delete_request  
from src.helpers.payload_manager import register_client_payload


cartId = None
itemId = None
productId = None
accessToken = None
def test_register_api_client():
    payload = register_client_payload()
    response = post_request(Register_Client_url, headers=headers, payload=payload)
    
    print("Status Code:", response.status_code)
    pretty_response = json.dumps(response.json(), indent=4)
    print("Response:\n", pretty_response)
    global accessToken
    accessToken = response.json()["accessToken"]



    