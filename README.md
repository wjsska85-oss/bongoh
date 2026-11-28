# bongoh

## 설치

```bash
pip install git+https://github.com/wjsska85-oss/bongoh@v0.2.0
```

## 사용법

```bash
bongoh --version          # 버전 출력
bongoh hello 철수         # 안녕하세요, 철수님!
bongoh a.txt b.txt        # 파일별 줄 수 (예: "3 a.txt")
python -m bongoh hello 철수
```

## 개발

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## 릴리스 절차

1. `src/bongoh/__init__.py`의 `__version__`을 올린다.
2. `CHANGELOG.md`에 새 버전 항목을 추가한다.
3. 커밋 후 `vX.Y.Z` 태그를 푸시하고 GitHub Release를 만든다.

## 라이선스

MIT — [LICENSE](LICENSE) 참고.
