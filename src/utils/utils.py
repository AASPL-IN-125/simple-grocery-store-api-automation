import requests
import json

def get_request(endpoint,headers=None):
    response = requests.get(endpoint, headers=headers)
    pretty_response = json.dumps(response.json(), indent=4)
    print(pretty_response)
    print(response.status_code)
    return response

def post_request(endpoint, payload, headers=None):
    response = requests.post(endpoint, json=payload, headers=headers)
    pretty_response = json.dumps(response.json(), indent=4)
    print(pretty_response)
    print(response.status_code)
    return response

def patch_request(endpoint, payload, headers=None):
    response = requests.patch(endpoint, json=payload, headers=headers)

    try:
        pretty_response = json.dumps(response.json(), indent=4)
        print(pretty_response)
    except:
        print("No JSON response")

    print(response.status_code)
    return response

def put_request(endpoint, payload, headers=None):
    response = requests.put(endpoint, json=payload, headers=headers)

    try:
        pretty_response = json.dumps(response.json(), indent=4)
        print(pretty_response)
    except:
        print("No JSON response")

    print(response.status_code)
    return response

def delete_request(endpoint, headers=None):
    response = requests.delete(endpoint, headers=headers)

    try:
        pretty_response = json.dumps(response.json(), indent=4)
        print(pretty_response)
    except:
        print("No JSON response")

    print(response.status_code)
    return response


# def patch_request(endpoint, payload, headers=None):
#     response = requests.patch(endpoint, json=payload, headers=headers)
#     pretty_response = json.dumps(response.json(), indent=4)
#     print(pretty_response)
#     print(response.status_code)
#     return response


# def put_request(endpoint, payload, headers=None):
#     response = requests.put(endpoint, json=payload, headers=headers)
#     pretty_response = json.dumps(response.json(), indent=4)
#     print(pretty_response)
#     print(response.status_code)
#     return response


# def delete_request(endpoint, headers=None):
#     response = requests.delete(endpoint, headers=headers)

#     # Some DELETE APIs return empty response
#     try:
#         pretty_response = json.dumps(response.json(), indent=4)
#         print(pretty_response)
#     except:
#         print("No JSON response")

#     print(response.status_code)
#     return response
# def patch_request(endpoint, payload, headers=None):
#     response = requests.patch(endpoint, json=payload, headers=headers)
#     pretty_response = json.dumps(response.json(), indent=4)
#     print(pretty_response)
#     print(response.status_code)
#     return response



# def put_request(endpoint, payload, headers=None):
#     response = requests.put(endpoint, json=payload, headers=headers)
#     pretty_response = json.dumps(response.json(), indent=4)
#     print(pretty_response)
#     print(response.status_code)
#     return response



# def delete_request(endpoint, headers=None):
#     response = requests.delete(endpoint, headers=headers)
#     pretty_response = json.dumps(response.json(), indent=4)
#     print(pretty_response)
#     print(response.status_code) 
#     return response


