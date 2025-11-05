from app.data.database import Base, engine
from app.server import run_server
from app.data import models

if __name__ == "__main__":
    print("Creando base de datos...")
    Base.metadata.create_all(bind=engine)
    print("Servidor corriendo en http://localhost:8080")
    run_server()