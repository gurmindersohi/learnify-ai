PY=python

.PHONY: dev-api dev-web

dev-api:
	uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000

dev-web:
	cd web && $(PY) -m http.server 8001

