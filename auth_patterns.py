import requests


def create_auth_headers(api_key, auth_type):
    """Return the right headers dictionary for the type of auth an API uses."""
    if auth_type == "bearer":
        return {"Authorization": f"Bearer {api_key}"}
    if auth_type == "api-key":
        return {"X-API-Key": api_key}
    raise ValueError(f"Unknown auth type: {auth_type} (use 'bearer' or 'api-key')")


# 1. /user needs to know who you are, so no token = 401
response = requests.get("https://api.github.com/user", timeout=10)
print("GET https://api.github.com/user (no token)")
print(f"  Status: {response.status_code}")
print(f"  Message: {response.json().get('message')}")

# 2. /users/octocat is public, so it works without a token
response = requests.get("https://api.github.com/users/octocat", timeout=10)
print("\nGET https://api.github.com/users/octocat (no token)")
print(f"  Status: {response.status_code}")
print(f"  Name: {response.json().get('name')}")
print(f"  Requests left this hour (unauthenticated): {response.headers.get('X-RateLimit-Remaining')}")

# 3. building headers (fake key - real ones should come from an environment variable)
print("\ncreate_auth_headers examples:")
print(f"  bearer:  {create_auth_headers('my-fake-key-123', 'bearer')}")
print(f"  api-key: {create_auth_headers('my-fake-key-123', 'api-key')}")
