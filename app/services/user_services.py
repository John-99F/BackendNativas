from app.data.database import SessionLocal
from sqlalchemy import select
from app.data.models.users import User

session = SessionLocal()
#Obtiene el listado de los usuarios
def list_users(): 
    users = session.query(User).all()
    session.close()
    return [u.to_dict() for u in users]

#Crea a los usuarios
def create_user(name, surName, birthday, email, password):
    user = User(name=name, surName=surName, birthday=birthday,  email=email, password=password)
    session.add(user)
    session.commit()
    session.refresh(user)
    session.close()
    return user.to_dict()

#Obtiene a los usuarios apartir de email y contraseña
def login(email, password):
    statement = select(User).filter_by(email= email, password= password)
    user = session.scalars(statement).all()
    session.close()
    return [u.to_dict() for u in user]
