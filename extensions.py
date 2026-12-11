# extensions.py
# Objek ekstensi dibuat di file terpisah supaya tidak terjadi import melingkar
# (app.py, models.py, dan forms.py sama-sama membutuhkan db).

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
