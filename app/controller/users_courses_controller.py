from app.services.users_course_services import get_all_users_courses, add_course_to_user
from app.util.json_response import json_response
import json


#Controlador que obtiene todos los usuarios con curso - GET 
def get_users_courses(handler):
    courses= get_all_users_courses()
    json_response(handler, courses)

#Controlador que añade el curso al usuario - POST
def post_course_to_user(handler):
    length = int(handler.headers.get("Content-Length", 0))
    body = handler.rfile.read(length)
    data = json.loads(body)
    new_user_course = add_course_to_user(data["user_id"], data["course_id"], data["score"])
    json_response(handler, new_user_course, status=200)