from vanna.flask import VannaFlaskApp

from app.vn import vn
from app.config import ui_config as config

ui = VannaFlaskApp(
    vn,
    title=config.get("title"),
    logo=config.get("logo"),
    allow_llm_to_see_data=True,
)
