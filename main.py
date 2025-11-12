from fastapi import FastAPI
from app.data.database import Base, engine
from app.controller import user_controller, course_controller, users_courses_controller, question_controller

app = FastAPI(
    title="QuizBee Backend",
    description="Que tan avispa eres",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

# Incluir routers
app.include_router(user_controller.router)
app.include_router(course_controller.router)
app.include_router(users_courses_controller.router)
app.include_router(question_controller.router)

@app.get("/")
def read_root():
    return {"message": "Servidor corriendo en http://localhost:8080"}

if __name__ == "__main__":
    import uvicorn
    print("🚀 Servidor corriendo en http://localhost:8080")
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True,  log_level="debug")
