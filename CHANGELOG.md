# Changelog

이 프로젝트의 주요 변경 사항을 기록합니다.
형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를,
버전은 [Semantic Versioning](https://semver.org/lang/ko/)을 따릅니다.

## [Unreleased]

## [0.2.0] - 2026-11-28

### Added
- `bongoh FILE [FILE ...]`: 파일의 줄 수를 출력 (마지막 줄에 줄바꿈이 없어도 한 줄로 셈, 없는 파일은 오류 메시지와 종료 코드 1)
- `bongoh hello NAME`: 인사말 출력 (`안녕하세요, NAME님!`)

### Changed
- CI 러너를 `ubuntu-22.04`로 고정 (Python 3.9 테스트 유지)

## [0.1.0] - 2026-11-28

### Added
- 초기 Python 패키지 구조 (`src/` 레이아웃, hatchling 빌드)
- `bongoh` CLI 및 `python -m bongoh` 진입점 (`--version` 지원)
- pytest 테스트와 GitHub Actions CI (Python 3.9–3.13)

[Unreleased]: https://github.com/wjsska85-oss/bongoh/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/wjsska85-oss/bongoh/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/wjsska85-oss/bongoh/releases/tag/v0.1.0
