from fastapi import APIRouter, HTTPException, Body
from app.services.question_services import get_all_questions, get_question_by_course_id, post_question

router = APIRouter(prefix="/questions", tags=["Question"])

# Controlador que obtiene todos las preguntas - GET
@router.get("/")
def get_all():
    try: 
        questions = get_all_questions()
        return {"status": "success", "data":questions}
    except Exception as exception:
        raise HTTPException(status_code=500, detail=str(exception)) 


# Controlador que crea las preguntas - POST 
@router.post("/")
def create_question(question_data: dict = Body(...)):
    try: 
        question = post_question(
            question_data["question"],
            question_data["optionA"],
            question_data["optionB"],
            question_data["optionC"],
            question_data["optionD"],
            question_data["correctAnswer"],
            question_data["course_id"],
        )
        return {"status": "success", "data": question}
    except Exception as exception: 
        raise HTTPException(status_code=400, detail=str(exception))
    
 # Controlar que obtiene las preguntas por el ID del usuarios - POST   
@router.post("/byId")
def get_question_by_id(course_id: dict = Body(...)):
    try:
        questions = get_question_by_course_id(course_id["course_id"])
        if not questions:
            raise HTTPException(status_code=400, detail= "NO EXISTEN PREGUNTAS PARA ESE CURSO")
        return {"status": "success", "data": questions}
    except Exception as e: 
        raise HTTPException(status_code=400, detail=str(e))   
