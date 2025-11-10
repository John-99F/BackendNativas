from fastapi import APIRouter, HTTPException, Body
from app.services.course_services import get_all_course, post_course

router = APIRouter(prefix="/courses", tags=["Courses"])

# Controlador que obtiene todos los cursos - GET
@router.get("/")
def get_courses():
    try:
        courses = get_all_course()
        return {"status": "success", "data": courses}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Controlador que crea un nuevo curso - POST
@router.post("/")
def create_course(course_data: dict = Body(...)):
    try:
        new_course = post_course(
            course_data["name_course"],
            course_data["count_question"]
        )
        return {"status": "success", "data": new_course}
    except KeyError:
        raise HTTPException(status_code=400, detail="Faltan campos obligatorios")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
