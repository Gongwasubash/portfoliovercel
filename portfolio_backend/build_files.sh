#!/bin/bash

# Install dependencies
pip3 install -r requirements.txt

# Collect static files
python3 manage.py collectstatic --noinput

# Run migrations
python3 manage.py migrate

# Create admin user
python3 manage.py create_admin

# Populate data
python3 manage.py populate_from_static
python3 manage.py populate_videos_from_static