import re

from sap_log_analyzer.models.log_type import LogType, Regex

SCC_CORE_PATTERN = re.compile(Regex.SCC_CORE)
SCC_ACCESS_PATTERN = re.compile(Regex.SCC_ACCESS)
IS_TRACE_PATTERN = re.compile(Regex.IS_TRACE)
IS_ACCESS_PATTERN = re.compile(Regex.IS_ACCESS)


def classify_log(lines: list[str]) -> LogType:
    for line in lines:
        if line.startswith("Entry format: Timestamp#Level#"):
            return LogType.SCC_CORE

        if SCC_CORE_PATTERN.search(line):
            return LogType.SCC_CORE

        if SCC_ACCESS_PATTERN.search(line):
            return LogType.SCC_ACCESS

        if IS_TRACE_PATTERN.search(line):
            return LogType.IS_TRACE

        if IS_ACCESS_PATTERN.search(line):
            return LogType.IS_ACCESS

    return LogType.UNKNOWN
