# tests/api/test_users_api.py

def test_get_user_success(client):
    response = client.get("/users/1")

    assert response.status_code == 200

    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Alice"
    assert data["age"] == 25

def test_get_user_not_found(client):
    response = client.get("/users/11")

    error = response.json()
    assert error["detail"] == "User not found"
    assert response.status_code == 404.

def test_get_user_negative_id(client):
    response = client.get("/users/-1")

    error = response.json()
    assert error["detail"] == "Enter positive integer"
    assert response.status_code == 400.

def test_get_user_invalid_id(client):
    response = client.get("/users/ba")
    assert response.status_code == 422
# #This is pure API response validation.