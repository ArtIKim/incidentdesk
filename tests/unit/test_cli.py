import pytest

from incidentdesk import __version__
from incidentdesk import cli


def test_version_prints_and_exits(capsys):
    with pytest.raises(SystemExit) as exc:
        cli.main(["--version"])

    assert exc.value.code == 0
    captured = capsys.readouterr()
    assert captured.out == f"incidentdesk {__version__}\n"
    assert captured.err == ""


def test_command_is_still_required(capsys):
    with pytest.raises(SystemExit) as exc:
        cli.main([])

    assert exc.value.code == 2
    assert "required: command" in capsys.readouterr().err


def test_seed_command_still_dispatches(monkeypatch):
    calls = []
    monkeypatch.setattr(cli, "cmd_seed", lambda args: calls.append(args.reset))

    cli.main(["seed", "--reset"])

    assert calls == [True]
