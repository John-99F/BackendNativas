from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.data.database import Base

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    question = Column(String(200))
    optionA = Column(String(200))
    optionB = Column(String(200))
    optionC = Column(String(200))
    optionD = Column(String(200))
    correctAnswer = Column(Integer)
    course_id = Column(Integer, ForeignKey("course.id"), nullable=False)

    # relación con Course
    course = relationship("Course", back_populates="questions")

    def to_dict(self):
        return {
            "id": self.id,
            "question": self.question,
            "optionA": self.optionA,
            "optionB": self.optionB,
            "optionC": self.optionC,
            "optionD": self.optionD,
            "correctAnswer": self.correctAnswer,
            "course_id": self.course_id
        }
