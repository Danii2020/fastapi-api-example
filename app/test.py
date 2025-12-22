def test_client(client):
    response = client.post("/customers/", json={
        "name": "John Doe",
        "description": "This is a test customer",
        "email": "test@test.com",
        "age": 25
    })
    assert response.status_code == 200
    assert response.json()