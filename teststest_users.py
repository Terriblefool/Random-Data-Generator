from services.generator import generate_users


def test_generate_users():
    users = generate_users(3)

    assert len(users) == 3
    assert "email" in users[0]