#!/bin/sh
celery -A app.core.celery:celery_app worker --pool=solo --loglevel=info &
exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}