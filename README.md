# Task Manager API
API REST para gestionar tareas.

## Tecnologías
* Python 3.14
* FastAPI
* SQLAlchemy
* PostgreSQL
* Docker
* Python-JOSE para JWT
* Passlib
* Pydantic

## Instrucciones
1. Clonar el repositorio:
   ~~~
   git clone https://github.com/JeremyGM1/Task-Manager-API.git
   ~~~
2. Crear la base de datos y levantar la API:
   ~~~
   docker compose up
   ~~~
3. Documentación: http://localhost:8000/redoc

## Ejemplo de uso en Postman
POST http://localhost:8000/tasks
Body raw
~~~
{
    "title": "Lavar el auto",
    "description": "Llever el auto al lavadero a las 14:00",
    "status": "pending"
}
~~~
POST http://localhost:8000/auth/login
Body raw
~~~
{
    "username": "admin",
    "password": "admin123"
}
~~~

4. También puede usarce en Swagger: http://localhost:8000/docs
