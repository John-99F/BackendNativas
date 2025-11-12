from app.data.database import SessionLocal
from sqlalchemy import Select
from app.data.models.question import Question


session = SessionLocal()

#Obtiene el listado de todas las  preguntas solo TEST 
def get_all_questions():
    try: 
        questions = session.query(Question).all()
        text = [q.to_dict() for q in questions]
        return text
    except Exception as e: 
        return e
    finally:     
         session.close()
  

#Crea las preguntas con sus respuestas 
def post_question(questionDescription, 
                  optionA,
                  optionB,
                  optionC,
                  optionD, 
                  correctAnswer, 
                  course_id): 
    question = Question(question =questionDescription,
                         optionA = optionA, 
                         optionB = optionB, 
                         optionC= optionC, 
                         optionD= optionD, 
                         correctAnswer= correctAnswer, 
                         course_id= course_id )
    session.add(question)
    session.commit()
    session.refresh(question)
    session.close()
    return question.to_dict()

#Obtiene las preguntas acorde al id del curso
def get_question_by_course_id(course_id):
    statement = Select(Question).filter_by(course_id= course_id)
    question = session.scalars(statement).all()
    session.close()
    return[u.to_dict() for u in question]