from app.adapters.controllers import task_controller, auth_controller
from app.adapters.repositories.user_repository import UserModel
from app.db import SessionLocal
from fastapi import FastAPI
from passlib.context import CryptContext
from sqlalchemy.exc import IntegrityError
import os
import uvicorn

app = FastAPI(title="Task Manager API")
app.include_router(task_controller.router)
app.include_router(auth_controller.router)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@app.on_event("startup")
def seed_default_user():
	session = SessionLocal()
	default_username = os.getenv("DEFAULT_USER", "admin")
	default_email = os.getenv("DEFAULT_EMAIL", "admin@example.com")
	default_password = os.getenv("DEFAULT_PASSWORD", "admin123")
	if len(default_password) > 72:
		print("Warning: Password too long for bcrypt, truncating to 72 characters.")
		default_password = default_password[:72]
	existing_user = session.query(UserModel).filter_by(username=default_username).first()
	if existing_user:
		print(f"User '{default_username}' already exists.")
		session.close()
		return
	password_hash = pwd_context.hash(default_password)
	user = UserModel(username=default_username, email=default_email, password_hash=password_hash)
	try:
		session.add(user)
		session.commit()
		print(f"Default user '{default_username}' created successfully.")
	except IntegrityError:
		session.rollback()
		print(f"User '{default_username}' already exists (race condition).")
	finally:
		session.close()

if __name__ == "__main__":
	uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)