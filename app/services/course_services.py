from app.data.database import SessionLocal
from sqlalchemy import select
from app.data.models.course import Course

session = SessionLocal()

#Obtiene todos los cursos - GET 
def get_all_course():
    courses = session.query(Course).all()
    session.close()
    return [u.to_dict() for u in courses]

#Crea el curso
def post_course(name_course, count_question):
    course = Course(name_course= name_course, count_question=count_question)
    session.add(course)
    session.commit()
    session.refresh(course)
    session.close()
    return course.to_dict()
