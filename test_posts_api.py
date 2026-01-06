import pytest
import requests

pip install -r requirements.txt

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture
def test_post():
    return {
        "title": "Pytest Test Post",
        "body": "Created via pytest",
        "userId": 1
    }


def test_create_post(test_post):
    """Тест: успешное создание поста"""
    response = requests.post(f"{BASE_URL}/posts", json=test_post)

    assert response.status_code == 201, f"Ожидался статус 201, получен {response.status_code}"

    created_post = response.json()

    # Проверка обязательных полей
    assert "id" in created_post, "В ответе отсутствует поле 'id'"
    assert isinstance(created_post["id"], int), "Поле 'id' должно быть числом"

    # Проверка соответствия данных
    for key in test_post:
        assert created_post[key] == test_post[key], f"Поле '{key}' не совпадает"


def test_update_post():
    """Тест: успешное изменение поста"""
    updated_data = {
        "title": "Updated Title via Pytest",
        "body": "Updated content",
        "userId": 1
    }

    response = requests.put(f"{BASE_URL}/posts/1", json=updated_data)

    assert response.status_code == 200, f"Ожидался статус 200, получен {response.status_code}"

    updated_post = response.json()

    for key, value in updated_data.items():
        assert updated_post[key] == value, f"Поле '{key}' не обновилось"


def test_delete_post():
    """Тест: успешное удаление поста"""
    # Сначала создаём пост для удаления
    new_post = {"title": "To be deleted", "body": "Temp post", "userId": 1}
    create_response = requests.post(f"{BASE_URL}/posts", json=new_post)
    post_id = create_response.json()["id"]

    # Удаляем пост
    delete_response = requests.delete(f"{BASE_URL}/posts/{post_id}")

    assert delete_response.status_code == 200, f"Ожидался статус 200, получен {delete_response.status_code}"
    assert delete_response.text == "", "Тело ответа должно быть пустым"

    # Проверяем, что пост удалён
    get_response = requests.get(f"{BASE_URL}/posts/{post_id}")
    assert get_response.status_code == 404, f"Пост не удалён (статус {get_response.status_code})"

pytest test_posts_api.py -v