import os


def env_or_default(name: str, default: str) -> str:
    """Like os.environ.get(name, default), but also falls back to default
    when the variable is present but empty. A freshly copied .env.example
    leaves some variables blank on purpose; python-dotenv then sets them to
    "" rather than leaving them unset, so plain os.environ.get(name, default)
    never reaches its fallback and the blank value sticks."""
    return os.environ.get(name) or default
