import os
from pathlib import Path

basedir = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "dev-secret-change-in-production"
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or f"sqlite:///{basedir / 'shambhuka.db'}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MIGRATIONS_DIR = str(basedir / "database" / "migrations")
    DATASET_XLSX = os.environ.get("DATASET_XLSX") or "Shambhuka.xlsx"


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


config_by_name = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}
