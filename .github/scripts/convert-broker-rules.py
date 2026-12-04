import argparse
import ipaddress
import json
import re
from pathlib import Path


FIELDS = {
    "DOMAIN-SUFFIX": "domain_suffix",
    "DOMAIN": "domain",
    "IP-CIDR": "ip_cidr",
    "IP-CIDR6": "ip_cidr",
}
DOMAIN = re.compile(r"[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)*")


def convert(path: Path) -> dict:
    groups = {field: [] for field in FIELDS.values()}
    for number, raw_line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith(("#", ";")):
            continue

        kind, _, entry = line.partition(",")
        value, *flags = (part.strip() for part in entry.split(","))
        field = FIELDS.get(kind.strip())
        try:
            if field is None or not value:
                raise ValueError("expected a supported rule type and a value")
            if field == "ip_cidr":
                if "/" not in value or flags not in ([], ["no-resolve"]):
                    raise ValueError("expected a CIDR prefix with optional no-resolve")
                ipaddress.ip_network(value, strict=False)
            elif flags or not DOMAIN.fullmatch(value):
                raise ValueError("expected a domain without flags")
        except ValueError as error:
            raise ValueError(f"{path.name}:{number}: {error}") from error

        groups[field].append(value)

    rules = [{field: values} for field, values in groups.items() if values]
    if not rules:
        raise ValueError(f"{path.name}: no rules found")
    return {"version": 2, "rules": rules}


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert Broker.list and Bank.list to sing-box JSON")
    parser.add_argument("directory", type=Path)
    directory = parser.parse_args().directory
    for name in ("Broker", "Bank"):
        try:
            data = convert(directory / f"{name}.list")
        except ValueError as error:
            parser.exit(1, f"{error}\n")
        output = directory / f"{name.lower()}.json"
        output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
