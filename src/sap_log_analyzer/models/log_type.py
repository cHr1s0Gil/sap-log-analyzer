from enum import StrEnum

class LogType(StrEnum):
    SCC_CORE = "SCC_CORE"
    SCC_ACCESS = "SCC_ACCESS"
    IS_TRACE = "IS_TRACE"
    IS_ACCESS = "IS_ACCESS"
    UNKNOWN = "UNKNOWN"

class Regex(StrEnum):
    SCC_CORE = r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d{3} [+-]\d{4}#[A-Z]+#"
    SCC_ACCESS = r"\[\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d{3} [+-]\d{4}\]"
    IS_TRACE = r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}#[+-]\d{4}#[A-Z]+#"
    IS_ACCESS = r"\[\d{2}/\d{2}/\d{4}:\d{2}:\d{2}:\d{2} [+-]\d{4}\]"