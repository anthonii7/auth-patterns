# Auth Pattern Recognition

## Part 1: Documentation Reading

### OpenAI API

| Question | Answer |
|---|---|
| Auth method | API key, sent as a Bearer token |
| Where it goes | Request header |
| Header name | `Authorization: Bearer <api key>` |
| No auth? | 401 Unauthorized with an error saying no API key was provided |

The docs also say not to put the key in client-side code. Load it from an environment variable on the server.

### GitHub REST API

| Question | Answer |
|---|---|
| Auth method | Token, usually a personal access token (fine-grained is recommended). GitHub App tokens also work |
| Where it goes | Request header |
| Header name | `Authorization: Bearer <token>` (`Authorization: token <token>` also works) |
| No auth? | Public endpoints still work but with a much lower rate limit. Endpoints that need you to be logged in return 401 (like `/user`), and private stuff returns 404 or 403 |

## Part 2: Code

`auth_patterns.py`:
1. GET `https://api.github.com/user` with no token, which gives 401
2. GET `https://api.github.com/users/octocat` with no token, which gives 200 because it's public
3. `create_auth_headers(api_key, auth_type)` returns `{"Authorization": "Bearer ..."}` for `"bearer"` or `{"X-API-Key": "..."}` for `"api-key"`

Run it with:

```
pip install requests
python auth_patterns.py
```
