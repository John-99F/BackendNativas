from fastapi import APIRouter, HTTPException, Body
from app.services.user_services import list_users, create_user, login

router = APIRouter(prefix="/users", tags=["Users"])

# Controlador que obtiene todos los usuarios - GET
@router.get("/")
def get_users():
    users = list_users()
    return users

# Controlador que crea usuarios - POST
@router.post("/")
def post_user(user_data: dict = Body(...)):
    try:
        new_user = create_user(
            user_data["name"],
            user_data["surName"],
            user_data["birthday"],
            user_data["email"],
            user_data["password"]
        )
        return {"status": "success", "data": new_user}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Controlador que busca usuario por email y contraseña - POST
@router.post("/login")
def login_user(credentials: dict = Body(...)):
    try:
        user = login(credentials["email"], credentials["password"])
        if not user:
            raise HTTPException(status_code=401, detail="Credenciales inválidas")
        return {"status": "success", "data": user}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
