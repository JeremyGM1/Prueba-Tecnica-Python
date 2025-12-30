# Prueba Tecnica - Clean Architecture Example

Simple FastAPI example following a minimal Clean Architecture layout.

Run the API locally:

```bash
pip install -r requirements.txt
python index.py
# or
uvicorn index:app --reload
```

API endpoints:
- `GET /items`
- `POST /items`
- `GET /items/{id}`
- `PUT /items/{id}`
- `DELETE /items/{id}`
