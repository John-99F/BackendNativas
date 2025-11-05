from sqlalchemy import Column, Integer, String
from app.data.database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__="users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100))
    surName = Column(String(100))
    birthday = Column(String(100))
    email = Column(String(120), unique=True, index=True)
    password = Column(String(20))

    courses = relationship("UsersCourses", back_populates="user")

    def to_dict(self):
        return {
            "id":self.id, 
            "name": self.name,
            "surName": self.surName,
            "birthday": self.birthday,
            "email": self.email,
            "password":self.password
        }
