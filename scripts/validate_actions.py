"""Validate a generic action manifest without performing any action."""
import argparse
import json
from pathlib import Path
import re


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        actions = json.loads(args.manifest.read_text(encoding="utf-8"))
        if not isinstance(actions, list) or not actions:
            raise ValueError("provide a nonempty list of actions")
        seen = set()
        for action in actions:
            if not isinstance(action, dict) or set(action) != {"id", "kind", "confirmation"}:
                raise ValueError("each action needs id, kind and confirmation")
            action_id = action["id"]
            if not isinstance(action_id, str) or not re.fullmatch(r"[a-z][a-z0-9_.-]{1,63}", action_id):
                raise ValueError("invalid action ID")
            if action_id in seen:
                raise ValueError(f"duplicate action {action_id}")
            seen.add(action_id)
            if action["kind"] not in ("read", "write") or type(action["confirmation"]) is not bool:
                raise ValueError(f"invalid action policy for {action_id}")
            if action["kind"] == "write" and not action["confirmation"]:
                raise ValueError(f"write action {action_id} needs explicit confirmation")
        print(f"Validated {len(seen)} action declarations")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

