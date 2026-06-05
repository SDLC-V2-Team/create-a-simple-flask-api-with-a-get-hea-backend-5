# Flask Hello Health API

A simple Flask API with two endpoints:

- `GET /health` – returns empty body with status 200.
- `GET /` – returns "Hello World" with status 200.

## Quick Start

```bash
pip install -r requirements.txt
python app.py
```

The server starts on http://localhost:5000.

## Testing

```bash
pytest -v
```

## Docker

```bash
docker build -t flask-hello .
docker run -p 5000:5000 flask-hello
```
