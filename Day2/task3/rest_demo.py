import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def explain_status(code: int) -> str:
    """Return a clear explanation for common HTTP status codes."""
    messages = {
        200: "200 OK — The request succeeded and the server returned the expected data.",
        201: "201 Created — The request succeeded and a new resource was created.",
        400: "400 Bad Request — The server could not process the request due to invalid client syntax or data.",
        401: "401 Unauthorized — Authentication is missing or invalid for this resource.",
        404: "404 Not Found — The requested resource could not be found on the server.",
        500: "500 Internal Server Error — Something went wrong on the server while handling the request.",
    }
    return messages.get(code, f"{code} — Unhandled or less common HTTP status code.")


def main() -> None:
    # 1. GET /users -> print id, name, and email of the first 5 users
    print("--- 1. GET /users (First 5 Users) ---")
    users_res = requests.get(f"{BASE_URL}/users", timeout=10)
    print("Status:", explain_status(users_res.status_code))
    users = users_res.json()[:5]
    for user in users:
        print(f"ID: {user['id']} | Name: {user['name']} | Email: {user['email']}")

    # 2. POST /posts -> send JSON body and print status code (201) and returned id
    print("\n--- 2. POST /posts ---")
    new_post_payload = {
        "title": "Learning REST APIs with Python",
        "body": "Testing POST requests using JSONPlaceholder.",
        "userId": 1,
    }
    post_res = requests.post(f"{BASE_URL}/posts", json=new_post_payload, timeout=10)
    print("Status Code:", post_res.status_code, "|", explain_status(post_res.status_code))
    print("Returned ID:", post_res.json().get("id"))

    # 3. PUT, PATCH, and DELETE /posts/1 -> print each status code (200)
    print("\n--- 3. PUT, PATCH, and DELETE /posts/1 ---")
    put_payload = {
        "id": 1,
        "title": "Updated Post Title",
        "body": "Full replacement of post 1.",
        "userId": 1,
    }
    put_res = requests.put(f"{BASE_URL}/posts/1", json=put_payload, timeout=10)
    print("PUT /posts/1 Status Code:", put_res.status_code)

    patch_payload = {"title": "Partially Patched Title"}
    patch_res = requests.patch(f"{BASE_URL}/posts/1", json=patch_payload, timeout=10)
    print("PATCH /posts/1 Status Code:", patch_res.status_code)

    delete_res = requests.delete(f"{BASE_URL}/posts/1", timeout=10)
    print("DELETE /posts/1 Status Code:", delete_res.status_code)

    # 4. GET /posts/9999 -> print status code (404) with a friendly message
    print("\n--- 4. GET /posts/9999 ---")
    missing_res = requests.get(f"{BASE_URL}/posts/9999", timeout=10)
    print("Status Code:", missing_res.status_code)
    if missing_res.status_code == 404:
        print("Friendly Message: Hmm, we couldn't find post #9999—it doesn't exist or may have been removed.")

    # 5. Quick check of explain_status() across required codes
    print("\n--- 5. explain_status() Check ---")
    for code in [200, 201, 400, 401, 404, 500]:
        print(explain_status(code))


if __name__ == "__main__":
    main()