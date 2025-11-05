from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.data.database import Base

class UsersCourses(Base):
    __tablename__ = "UsersCourses"

    id = Column(Integer, primary_key=True, index= False, autoincrement= True)
    user_id = Column(Integer, ForeignKey("users.id"))
    course_id = Column(Integer, ForeignKey("course.id"))
    score = Column(Float, default=0.0)


    user= relationship("User", back_populates="courses")
    course= relationship("Course", back_populates="users")

    def to_dict(self):
        return {
            "user":self.user.to_dict(),
            "course": self.course.to_dict(),
            "score": self.score
        }