
def register_user(client):
    """Create a test user and return the signup response."""

    return client.post(
        "/api/auth/signup",
        json={
            "full_name": "Test User",
            "email": "test@example.com",
            "password": "TestPassword123!"
        }
    )


def login_user(client):
    """Register and authenticate a test user."""

    register_user(client)

    return client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "TestPassword123!"
        }
    )


def test_signup_success(client):
    response = register_user(client)

    assert response.status_code == 201

    data = response.json()

    assert data["full_name"] == "Test User"
    assert data["email"] == "test@example.com"
    assert data["is_active"] is True

    assert "hashed_password" not in data
    assert "password" not in data


def test_signup_duplicate_email(client):
    first_response = register_user(client)

    assert first_response.status_code == 201

    second_response = register_user(client)

    assert second_response.status_code == 409


def test_login_success(client):
    response = login_user(client)

    assert response.status_code == 200

    data = response.json()

    assert data["token_type"] == "bearer"
    assert isinstance(data["access_token"], str)
    assert len(data["access_token"]) > 0


def test_login_wrong_password(client):
    register_user(client)

    response = client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "WrongPassword123!"
        }
    )

    assert response.status_code == 401


def test_current_user_without_token(client):
    response = client.get("/api/auth/me")

    assert response.status_code == 401


def test_current_user_with_valid_token(client):
    login_response = login_user(client)

    token = login_response.json()["access_token"]

    response = client.get(
        "/api/auth/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["email"] == "test@example.com"
    assert data["full_name"] == "Test User"
