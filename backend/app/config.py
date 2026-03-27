from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "My FastAPI Application"
    debug: bool = True
    database_url: str = "sqlite:///./test.db"
    cors_origins: list[str] = [
        "http://localhost",
        "http://localhost:3000",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000"
    ]
    static_dir: str = "static"
    images_dir: str = "images"

    class Config:
        env_file = ".env"

settings = Settings()