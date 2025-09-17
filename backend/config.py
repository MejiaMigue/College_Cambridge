# /backend/config.py
class Config:
    # Ejemplo para PostgreSQL. Ajusta si usas MySQL
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:mimesu@localhost:5432/colegio_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False