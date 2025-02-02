import os

ui_config = {
    "title": str(os.getenv("APP_TITLE", "Welcome to Vanna.AI")),
    "logo": str(os.getenv("APP_LOGO_URL", "https://img.vanna.ai/vanna-flask.svg")),
}
