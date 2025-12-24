from fastapi import status


def test_create_customer(client):
    response = client.post(
        "/customers",
        json={
            "name": "John Doe",
            "email": "email@email.com",
            "age": 25
        },
    )
    assert response.status_code == status.HTTP_201_CREATED

def test_read_customer(client):
    response = client.post(
        "/customers",
        json={
            "name": "John Doe",
            "email": "email@email.com",
            "age": 25
        },
    )
    customer_id: int = response.json().get("id", 0)
    response_read = client.get(
        f"/customers/{customer_id}"
    )
    assert response_read.json()["name"] == "John Doe"
    assert response_read.status_code == status.HTTP_200_OK

def test_update_customer(client):
    response = client.post(
        "/customers",
        json={
            "name": "John Doe",
            "email": "email@email.com",
            "age": 25
        },
    )
    customer_id: int = response.json().get("id", 0)
    response_update = client.patch(
        f"/customers/{customer_id}",
        json={
            "name": "Daniel",
            "age": 24
        }
    )
    assert response_update.json()["name"] == "Daniel"
    assert response_update.json()["age"] == 24
    assert response_update.status_code == status.HTTP_201_CREATED

def test_delete_customer(client):
    response = client.post(
        "/customers",
        json={
            "name": "John Doe",
            "email": "email@email.com",
            "age": 25
        },
    )
    customer_id: int = response.json().get("id", 0)
    response_delete = client.delete(
        f"/customers/{customer_id}",
    )
    assert response_delete.status_code == status.HTTP_200_OK