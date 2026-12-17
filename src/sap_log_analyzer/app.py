from pathlib import Path

from sap_log_analyzer.classifier.log_classifier import classify_log
from sap_log_analyzer.reader.log_reader import get_log_files, read_sample_lines

BASE_DIR = Path(__file__).resolve().parents[2]
LOG_DIR = BASE_DIR / "logs"

def main() -> None:
    file_list = get_log_files(LOG_DIR)

    for file in file_list:
        sample_lines = read_sample_lines(file)
        log_type = classify_log(sample_lines)
        print(f"file = {file}, log_type = {log_type}")

if __name__ == "__main__":
    main()