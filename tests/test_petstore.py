import requests

URL = "https://petstore.swagger.io/v2"
pet_id = None
pet_name = "Purr"
user_name = "Kate Middleton"
user_email = "gesad13954@fermiro.com"

# Add a new pet to the store
def test_create_pet():
    create_pet = requests.post(url = f"{URL}/pet",
                               headers = {"Content-Type": "application/json"},
                               json = {"id": 0,
                                       "category": {"id": 0, "name": "string"},
                                       "name": f"{pet_name}",
                                       "photoUrls": ["string"],
                                       "tags": [{"id": 0,
                                                 "name": "custom"}],
                                       "status": "available"})
    global pet_id
    pet_id = create_pet.json()["id"]
    pet_name_res = create_pet.json()["name"]
    pet_tag_res = create_pet.json()["tags"][0]["name"]
    assert create_pet.status_code == 200
    assert pet_name_res == pet_name
    assert pet_tag_res == "custom"

# Find pet by ID
def test_find_pet():
    find_pet = requests.get(url = f"{URL}/pet/{pet_id}",
                            headers = {"Content-Type": "application/json"})
    pet_status_res = find_pet.json()["status"]
    assert find_pet.status_code == 200
    assert pet_status_res == "available"

# Deletes a pet
def test_delete_pet():
    delete_pet = requests.delete(url = f"{URL}/pet/{pet_id}",
                                 headers={"Content-Type": "application/json"})
    assert delete_pet.status_code == 200

# Create user
def test_create_user():
    create_user = requests.post(url = f"{URL}/user",
                                headers = {"Content-Type": "application/json"},
                                json = {"id": 0,
                                        "username": f"{user_name}",
                                        "firstName": "string",
                                        "lastName": "string",
                                        "email": f"{user_email}",
                                        "password": "string",
                                        "phone": "string",
                                        "userStatus": 0
                                        })
    assert create_user.status_code == 200

# Update user
def test_update_user():
    update_user = requests.put(url = f"{URL}/user/{user_name}",
                               headers={"Content-Type": "application/json"},
                               json={"id": 0,
                                     "username": "Mike",
                                     }
                               )
    assert update_user.status_code == 200

