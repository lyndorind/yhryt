# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Community health files (`LICENSE`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`).
- Issue templates (`bug_report.md`, `feature_request.md`) and Pull Request template.

## [0.1.0] - 2026-12-04

### Added
- Initial FastAPI REST service setup with `uv` package manager.
- Root endpoint `GET /` returning welcome message.
- Health check endpoint `GET /health` returning service status.
- Service version endpoint `GET /version`.
- Items endpoints `GET /items` and `GET /items/{item_id}`.
- Service metadata endpoint `GET /info`.

## [0.2.0] - 2026-12-10

### Added
- New monitoring endpoint `GET /status` returning service runtime state and startup timestamp.