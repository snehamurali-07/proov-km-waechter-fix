# log_util.py
# Minimal in-process logger for the nightly fleet report.
# Written in 2013. Cleaned up 2024.

import time

LOG_LINES: list[str] = []   # module-level buffer; flushed to disk by flush_log()


def log(message: str) -> None:
    """Append a timestamped line to the in-memory log and print it."""
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] {message}"
    LOG_LINES.append(line)
    print(line)


def flush_log(path: str) -> None:
    """Write buffered log lines to *path* (append mode) and clear the buffer."""
    with open(path, "a") as f:
        for line in LOG_LINES:
            f.write(line + "\n")
    LOG_LINES.clear()
