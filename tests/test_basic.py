import pytest

import bongoh
from bongoh.__main__ import count_lines, greet, main

VERSION = bongoh.__version__


def test_version_is_set():
    assert VERSION
    assert VERSION.count(".") == 2


def test_main_without_args(capsys):
    assert main([]) == 0
    assert capsys.readouterr().out == f"bongoh {VERSION}\n"


def test_version_flag(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert VERSION in capsys.readouterr().out


def test_greet():
    assert greet("철수") == "안녕하세요, 철수님!"


def test_hello_command(capsys):
    assert main(["hello", "영희"]) == 0
    assert capsys.readouterr().out == "안녕하세요, 영희님!\n"


def test_hello_requires_name(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["hello"])
    assert exc.value.code == 2


@pytest.mark.parametrize(
    "content, expected",
    [
        (b"", 0),
        (b"one\n", 1),
        (b"one\ntwo\nthree\n", 3),
        (b"one\ntwo", 2),
        (b"\n\n", 2),
    ],
)
def test_count_lines(tmp_path, content, expected):
    f = tmp_path / "f.txt"
    f.write_bytes(content)
    assert count_lines(f) == expected


def test_count_command(tmp_path, capsys):
    a = tmp_path / "a.txt"
    b = tmp_path / "b.txt"
    a.write_text("1\n2\n3\n", encoding="utf-8")
    b.write_text("한 줄", encoding="utf-8")
    assert main([str(a), str(b)]) == 0
    assert capsys.readouterr().out == f"3 {a}\n1 {b}\n"


def test_count_missing_file(tmp_path, capsys):
    good = tmp_path / "good.txt"
    good.write_text("x\n", encoding="utf-8")
    missing = tmp_path / "missing.txt"
    assert main([str(missing), str(good)]) == 1
    out, err = capsys.readouterr()
    assert out == f"1 {good}\n"
    assert "missing.txt" in err
