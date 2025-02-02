from typing import Dict


def generate_sqlalchemy_url(driver: str, config: Dict[str, str]):
    return (
        f'{driver}://{config.get("user", "")}:{config.get("password", "")}@'
        f'{config.get("host", "")}:{config.get("port", "")}/{config.get("database", "")}'
    )
