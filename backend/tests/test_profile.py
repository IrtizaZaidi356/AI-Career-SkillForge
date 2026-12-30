
def get_auth_headers(client):
    """Register a test user and return JWT authorization headers."""

    client.post(
        "/api/auth/signup",
        json={
            "full_name": "Profile Test User",
            "email": "profile@example.com",
            "password": "TestPassword123!"
        }
    )

    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "profile@example.com",
            "password": "TestPassword123!"
        }
    )

    token = login_response.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }


def test_get_profile(client):
    headers = get_auth_headers(client)

    response = client.get(
        "/api/profile/me",
        headers=headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["experience_level"] == "beginner"
    assert data["learning_goal"] is None
    assert data["preferred_response_language"] == "roman_urdu"


def test_update_profile(client):
    headers = get_auth_headers(client)

    response = client.patch(
        "/api/profile/me",
        headers=headers,
        json={
            "experience_level": "intermediate",
            "learning_goal": "Become a Python Developer",
            "preferred_response_language": "roman_urdu"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["experience_level"] == "intermediate"
    assert data["learning_goal"] == "Become a Python Developer"
    assert data["preferred_response_language"] == "roman_urdu"


def test_profile_partial_update(client):
    headers = get_auth_headers(client)

    client.patch(
        "/api/profile/me",
        headers=headers,
        json={
            "experience_level": "advanced",
            "learning_goal": "Learn AI Engineering"
        }
    )

    response = client.patch(
        "/api/profile/me",
        headers=headers,
        json={
            "preferred_response_language": "english"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["experience_level"] == "advanced"
    assert data["learning_goal"] == "Learn AI Engineering"
    assert data["preferred_response_language"] == "english"


def test_profile_invalid_experience_level(client):
    headers = get_auth_headers(client)

    response = client.patch(
        "/api/profile/me",
        headers=headers,
        json={
            "experience_level": "expert"
        }
    )

    assert response.status_code == 422


def test_profile_without_token(client):
    response = client.get("/api/profile/me")

    assert response.status_code == 401
