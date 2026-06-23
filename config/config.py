import os


class Config:
    SECRET_KEY = "lotecontrol_secret_key"

    SQLALCHEMY_DATABASE_URI = "sqlite:///lotecontrol.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False
