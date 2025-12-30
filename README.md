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
   docker compose up --build
   ~~~
3. Entrar a la interfaz de Swagger Documentación: http://localhost:8000/docs
4. Entrar al endpoint /auth/login e ingresar las siguientes credenciales y copiar el access_token en la respuesta
   ~~~
   {
      "username": "admin",
      "password": "admin123"
   }
   ~~~

   Ejemplo de respuesta
   ~~~
   {
      "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJhZG1pbiJ9.f5foN9sVuAKTdTQvR86MOzESfjW8bV5qW3eA1KjRujY",
      "token_type": "bearer"
   }
   ~~~
5. Pegar el token en la pestaña de Authorize en la parte superior de Swagger

## Ejemplo de uso en Postman
POST http://localhost:8000/auth/login
Body raw
~~~
{
    "username": "admin",
    "password": "admin123"
}
~~~

Respuesta
~~~
{
    "access_token": "<JWT_TOKEN>",
    "token_type": "bearer"
}
~~~

POST http://localhost:8000/tasks

Body raw
~~~
{
    "title": "Lavar el auto",
    "description": "Llever el auto al lavadero a las 14:00",
    "status": "pending"
}
Authorization
{
   Type: Bearer token,
   Value: Bearer JWT Token
}
~~~


