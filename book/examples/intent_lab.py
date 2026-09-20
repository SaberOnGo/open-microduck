"""Chapter 13: deterministic, offline intent validation; no robot or network I/O.

All timestamps share one artificial clock. These are teaching values, not a
Microduck protocol or a production safety controller.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Intent:
    request_id: str
    action: str
    sent_ms: int
    ttl_ms: int


def decide(intent: Intent, now_ms: int, ready: bool, accepted: set[str]) -> str:
    if not intent.request_id or intent.ttl_ms <= 0:
        return "REJECT invalid request"
    if intent.action not in {"stop", "forward", "turn_left"}:
        return "REJECT action not allowed"
    if intent.request_id in accepted:
        return "REJECT duplicate"
    age_ms = now_ms - intent.sent_ms
    if age_ms < 0 or age_ms >= intent.ttl_ms:
        return "REJECT expired or clock mismatch"
    if intent.action != "stop" and not ready:
        return "REJECT not ready"
    accepted.add(intent.request_id)
    return f"ACCEPT {intent.action} intent only; no motor command"


def main() -> None:
    accepted: set[str] = set()
    now_ms = 1000
    cases = [
        (Intent("a", "forward", 900, 500), True,
         "ACCEPT forward intent only; no motor command"),
        (Intent("a", "forward", 900, 500), True, "REJECT duplicate"),
        (Intent("b", "forward", 500, 500), True,
         "REJECT expired or clock mismatch"),
        (Intent("c", "jump", 900, 500), True, "REJECT action not allowed"),
        (Intent("d", "forward", 900, 500), False, "REJECT not ready"),
        (Intent("e", "stop", 900, 500), False,
         "ACCEPT stop intent only; no motor command"),
    ]
    for index, (intent, ready, expected) in enumerate(cases, 1):
        actual = decide(intent, now_ms, ready, accepted)
        if actual != expected:
            raise AssertionError(f"Case {index}: {actual!r} != {expected!r}")
        print(f"{index}. {actual}")
    print("PASS: 6 offline teaching cases; no hardware exercised")


if __name__ == "__main__":
    main()
