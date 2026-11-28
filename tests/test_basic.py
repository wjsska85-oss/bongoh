import pytest

import bongoh
from bongoh.__main__ import main


def test_version():
    assert bongoh.__version__ == "0.1.0"


def test_main(capsys):
    assert main([]) == 0
    assert "bongoh 0.1.0" in capsys.readouterr().out


def test_version_flag(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert "0.1.0" in capsys.readouterr().out
