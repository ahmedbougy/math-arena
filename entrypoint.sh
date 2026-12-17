#!/bin/bash
flask db upgrade
flask seed-db
exec gunicorn --bind 0.0.0.0:5000 run:app