import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def get_log_files(directory: Path) -> list[Path]:
    if not directory.exists():
        raise FileNotFoundError(f"경로가 존재하지 않습니다. {directory}")

    if not directory.is_dir():
        raise NotADirectoryError(f"디렉터리가 아닙니다. {directory}")

    log_files: list[Path] = []

    for file in directory.iterdir():
        if not file.is_file() or file.suffix.lower() not in (".log", ".trc"):
            logger.warning("올바른 파일 형식이 아닙니다. filename=%s", file.name)
            continue
        log_files.append(file)

    return log_files


def read_sample_lines(file_path: Path, offset: int = 0, limit: int = 100) -> list[str]:
    if offset < 0:
        raise ValueError("offset은 0보다 커야합니다.")
    if limit <= 0:
        raise ValueError("limit은 0보다 커야합니다.")

    lines: list[str] = []
    with file_path.open("r", encoding="utf-8-sig") as file:
        for index, line in enumerate(file):
            if index < offset:
                continue

            lines.append(line.rstrip("\r\n"))
            if len(lines) >= limit:
                break

    return lines
