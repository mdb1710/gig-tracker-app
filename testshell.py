import jwt

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidXNlcm5hbWUiOiJ0ZXN0dXNlciIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk1MzA1MTQ0fQ.jrncDIbE1vVK5dSTD4Wlqh3Nby2y0gx8Sk1PAN1cq7Y"

decoded = jwt.decode(token, options={"verify_signature": False})
print(decoded)