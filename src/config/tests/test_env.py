from config.env import env_or_default


def test_falls_back_to_default_when_variable_is_absent(monkeypatch):
    monkeypatch.delenv("SOME_VAR", raising=False)
    assert env_or_default("SOME_VAR", "fallback") == "fallback"


def test_falls_back_to_default_when_variable_is_present_but_empty(monkeypatch):
    # The exact scenario that broke SECRET_KEY: a blank line in .env, which
    # python-dotenv loads as "" rather than leaving the variable unset.
    monkeypatch.setenv("SOME_VAR", "")
    assert env_or_default("SOME_VAR", "fallback") == "fallback"


def test_returns_the_actual_value_when_set(monkeypatch):
    monkeypatch.setenv("SOME_VAR", "real-value")
    assert env_or_default("SOME_VAR", "fallback") == "real-value"
