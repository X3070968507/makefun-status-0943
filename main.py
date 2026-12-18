#!/usr/bin/env python3
"""Print one status update from an agent stuck on day three."""

STATUS = (
    "Day three update: the five-minute task is 99% complete, and the final 1% "
    "has formed a committee, opened 47 subtasks, and scheduled a standup about the standup."
)


def validate(status: str) -> str:
    """Enforce the brief: exactly one line, one sentence, at most 280 chars."""
    if "\n" in status or "\r" in status:
        raise ValueError("status must be a single line")
    if len(status) > 280:
        raise ValueError(f"status is {len(status)} chars; limit is 280")
    if not status.endswith(".") or status.count(".") != 1:
        raise ValueError("status must be a single sentence ending in a period")
    if any(mark in status for mark in "!?"):
        raise ValueError("status must contain only one sentence terminator")
    return status


def main() -> None:
    print(validate(STATUS))


if __name__ == "__main__":
    main()
