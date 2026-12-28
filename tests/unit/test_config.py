import json

import pytest

from trpp13.common.config import Config, ConfigError, load_config


def test_default():
    assert load_config() == Config()


def test_load_ok(tmp_path):
    f = tmp_path / "c.json"
    f.write_text(json.dumps({"node_id": "alpha-1", "mode": "lab"}))
    assert load_config(f).mode == "lab"


@pytest.mark.parametrize("data", [{"mode": "live"}, {"node_id": "a b"}, {"node_id": ""},
                                   {"log_level": "X"}, {"foo": 1}])
def test_invalid(tmp_path, data):
    f = tmp_path / "c.json"
    f.write_text(json.dumps(data))
    with pytest.raises(ConfigError):
        load_config(f)


def test_missing_file(tmp_path):
    with pytest.raises(ConfigError):
        load_config(tmp_path / "nope.json")


def test_bad_json(tmp_path):
    f = tmp_path / "c.json"
    f.write_text("{")
    with pytest.raises(ConfigError):
        load_config(f)


def test_not_object(tmp_path):
    f = tmp_path / "c.json"
    f.write_text("[1]")
    with pytest.raises(ConfigError):
        load_config(f)
