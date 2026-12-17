#!/bin/bash
flask db upgrade
flask seed-db
exec gunicorn --bind 0.0.0.0:${PORT:-5000} run:app
