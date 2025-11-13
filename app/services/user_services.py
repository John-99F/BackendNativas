from app.data.database import SessionLocal
from sqlalchemy import select
from fastapi import HTTPException
from app.data.models.users import User

session = SessionLocal()
#Obtiene el listado de los usuarios
def list_users(): 
    users = session.query(User).all()
    session.close()
    return [u.to_dict() for u in users]

#Crea a los usuarios
def create_user(name, surName, birthday, email, password):
    try:
        # Verificar si el correo ya existe
        existing_user = session.query(User).filter(User.email == email).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="El correo ya está registrado")

        # Crear nuevo usuario
        new_user = User(
            name=name,
            surName=surName,
            birthday=birthday,
            email=email,
            password=password
        )

        session.add(new_user)
        session.commit()
        session.refresh(new_user)

        return new_user.to_dict()

    except Exception as e:
        session.rollback()  # 🧹 limpia la transacción
        raise HTTPException(status_code=400, detail=str(e))

    finally:
        session.close()

#Obtiene a los usuarios apartir de email y contraseña
def login(email, password):
    statement = select(User).filter_by(email= email, password= password)
    user = session.scalars(statement).all()
    session.close()
    return [u.to_dict() for u in user]
