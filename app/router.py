from app.controller import user_controller
from app.util import json_response

def handle_request(handler):
    path = handler.path
    method = handler.command

    if path == "/users" and method == "GET":
        return user_controller.get_users(handler)
    elif path == "/users" and method == "POST":
        return user_controller.post_user(handler)
    elif path == "/users/login" and method == "POST":
        return user_controller.login_user(handler)
    else:
        json_response(handler, {"error": "Not Found"}, status=404)
