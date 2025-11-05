from app.services.course_services import get_all_course, post_course 
from app.util.json_response import json_response
import json

#Controlador que obtiene todos los cursos - GET
def get_courses(handler): 
    courses = get_all_course()
    json_response(handler, courses)

#Controlador que crea el curso - POST 
def create_course(handler):
    length = int(handler.headers.get("Content-Length", 0))
    body = handler.rfile.read(length)
    data = json.loads(body)
    new_course = post_course(data["name_course"], data["count_question"])
    json_response(handler, new_course, status=200)