from fastapi import APIRouter, HTTPException, Body
from app.services.users_course_services import get_all_users_courses, add_course_to_user

router = APIRouter(prefix="/info-user", tags=["Users-Courses"])

# Controlador que obtiene todos los usuarios con curso - GET
@router.get("/")
def get_users_courses():
    try:
        courses = get_all_users_courses()
        return {"status": "success", "data": courses}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Controlador que añade el curso al usuario - POST
@router.post("/")
def post_course_to_user(data: dict = Body(...)):
    try:
        new_user_course = add_course_to_user(
            data["user_id"],
            data["course_id"],
            data["score"]
        )
        return {"status": "success", "data": new_user_course}
    except KeyError:
        raise HTTPException(status_code=400, detail="Faltan campos obligatorios")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
