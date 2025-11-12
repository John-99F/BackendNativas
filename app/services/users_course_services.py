from app.data.database import SessionLocal
from sqlalchemy import select
from app.data.models.users_courses import UsersCourses
from sqlalchemy.orm import joinedload


session = SessionLocal()

#Obtiene el listado de los usuarios con curso
def get_all_users_courses():
    session = SessionLocal()
    users_courses = (
        session.query(UsersCourses)
        .options(joinedload(UsersCourses.user))
        .options(joinedload(UsersCourses.course))
        .all()
    )

    data = [u.to_dict() for u in users_courses]  # Ya puedes usar las relaciones
    session.close()
    return data


#Añadir curso a usuario
def add_course_to_user(user_id, course_id, score):
    users_courses = UsersCourses(user_id= user_id, course_id= course_id, score=score)
    session.add(users_courses)
    session.commit()
    session.refresh(users_courses)
    data = users_courses.to_dict()  # 
    session.close()
    return data

#Obtiene a los usuarios por su id 
def get_by_id_user_and_id_courses(user_id, course_id):
    statement = select(UsersCourses).filter_by(user_id=user_id, course_id=course_id)
    userCourses = session.scalars(statement=statement).all()
    session.close()
    return [u.to_dict() for u in userCourses]