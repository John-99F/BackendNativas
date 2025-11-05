from app.controller import user_controller, course_controller, users_courses_controller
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
    elif path == "/courses" and method == "POST":
        return course_controller.create_course(handler)
    elif path == "/courses" and method == "GET":
        return course_controller.get_courses(handler)
    elif path == "/info-user" and method == "GET":
        return users_courses_controller.get_users_courses(handler)
    elif path == "/info-user" and method == "POST":
        return users_courses_controller.post_course_to_user(handler)
    else:
        json_response(handler, {"error": "Not Found"}, status=404)
