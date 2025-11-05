from app.services.user_services import list_users, create_user, login
from app.util.json_response import json_response
import json

#Controlador que obtiene todos los usuarios - GET
def get_users(handler):
    users = list_users()
    json_response(handler, users)

#Controlador que cree los usuarios - POST
def post_user(handler):
    length = int(handler.headers.get("Content-Length", 0))
    body = handler.rfile.read(length)
    data = json.loads(body)
    new_user = create_user(data["name"], data["surName"], data["birthday"], data["email"], data["password"])
    json_response(handler, new_user, status=200)

#Controlador que busca usuario por email y contraseña - POST
def login_user(handler):
    length = int(handler.headers.get("Content-Length", 0))
    body = handler.rfile.read(length)
    data = json.loads(body)
    user = login(data["email"], data["password"])
    json_response(handler, user, status=200)


