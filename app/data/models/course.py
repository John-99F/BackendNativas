from sqlalchemy import Column, Integer, String
from app.data.database import Base
from sqlalchemy.orm import relationship

class Course(Base):
    __tablename__ = "course"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name_course = Column(String(200))
    count_question = Column(Integer)

    users = relationship("UsersCourses", back_populates="course")

    def to_dict(self):
        return {
            "id": self.id,
            "name_course": self.name_course,
            "count_question": self.count_question
        }