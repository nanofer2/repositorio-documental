import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


BASE_DIR = Path(__file__).resolve().parent


class Config:

    SECRET_KEY = os.getenv("SECRET_KEY")

    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://"
        f"{os.getenv('MYSQL_ADDON_USER')}:"
        f"{os.getenv('MYSQL_ADDON_PASSWORD')}@"
        f"{os.getenv('MYSQL_ADDON_HOST')}:"
        f"{os.getenv('MYSQL_ADDON_PORT', '3306')}/"
        f"{os.getenv('MYSQL_ADDON_DB')}"
        f"?charset=utf8mb4"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    DOCUMENT_STORAGE_PATH = os.getenv(
        "DOCUMENT_STORAGE_PATH",
        "instance/documentos"
    )

    # La variable local puede reducir el límite, pero nunca elevarlo por encima
    # de 25 MB.
    MAX_CONTENT_LENGTH = max(
        1, min(int(os.getenv("MAX_CONTENT_LENGTH_MB", "25")), 25)
    ) * 1024 * 1024
