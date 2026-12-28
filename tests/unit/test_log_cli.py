import logging

from trpp13 import __version__
from trpp13.cli import main
from trpp13.common.log import RedactFilter, get_logger


def test_redaction():
    rec = logging.LogRecord("t", logging.INFO, "", 0, "token=abc123 ok", None, None)
    RedactFilter().filter(rec)
    assert "abc123" not in rec.msg and "token=***" in rec.msg


def test_logger_idempotent():
    a = get_logger("t1")
    b = get_logger("t1")
    assert a is b and len(a.handlers) == 1


def test_cli_version(capsys):
    assert main(["--version"]) == 0
    assert __version__ in capsys.readouterr().out


def test_cli_default():
    assert main([]) == 0


def test_cli_bad_config(tmp_path, capsys):
    assert main(["--config", str(tmp_path / "x.json")]) == 2
