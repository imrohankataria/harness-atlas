#!/usr/bin/env python3
"""Validate Harness Atlas catalog records without third-party dependencies."""

from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "harnesses"
VALID_CLASSES = {
    "coding-harness",
    "agent-runtime",
    "orchestrator",
    "framework",
    "meta-harness",
}
VALID_STATUSES = {
    "verified",
    "vendor-claimed",
    "community-reported",
    "unknown",
}
VALID_DEPLOYMENTS = {"local", "self-hosted", "managed-cloud", "hybrid"}
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED = {
    "schema_version",
    "slug",
    "name",
    "summary",
    "class",
    "project",
    "capabilities",
    "enterprise_controls",
    "claims",
    "last_reviewed",
}


def is_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def is_date(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        dt.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def validate_sources(sources: object, path: str, errors: list[str]) -> None:
    if not isinstance(sources, list):
        errors.append(f"{path}: sources must be an array")
        return
    for index, source in enumerate(sources):
        if not is_url(source):
            errors.append(f"{path}.sources[{index}]: expected an http(s) URL")


def validate_capability_map(value: object, path: str, errors: list[str]) -> None:
    if not isinstance(value, dict):
        errors.append(f"{path}: expected an object")
        return
    for name, capability in value.items():
        item_path = f"{path}.{name}"
        if not isinstance(capability, dict):
            errors.append(f"{item_path}: expected an object")
            continue
        status = capability.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"{item_path}.status: invalid evidence status {status!r}")
        validate_sources(capability.get("sources", []), item_path, errors)


def validate_card(card: object, source: Path) -> list[str]:
    errors: list[str] = []
    label = source.relative_to(ROOT).as_posix()
    if not isinstance(card, dict):
        return [f"{label}: top-level value must be an object"]

    missing = sorted(REQUIRED - card.keys())
    if missing:
        errors.append(f"{label}: missing required fields: {', '.join(missing)}")

    if card.get("schema_version") != "1.0.0":
        errors.append(f"{label}.schema_version: expected '1.0.0'")

    slug = card.get("slug")
    if not isinstance(slug, str) or not SLUG.fullmatch(slug):
        errors.append(f"{label}.slug: invalid slug")
    elif source.stem != slug:
        errors.append(f"{label}: filename must match slug {slug!r}")

    for field in ("name", "summary"):
        if not isinstance(card.get(field), str) or not card[field].strip():
            errors.append(f"{label}.{field}: expected a non-empty string")

    if card.get("class") not in VALID_CLASSES:
        errors.append(f"{label}.class: invalid class {card.get('class')!r}")

    project = card.get("project")
    if not isinstance(project, dict):
        errors.append(f"{label}.project: expected an object")
    else:
        for field in ("homepage", "repository"):
            if not is_url(project.get(field)):
                errors.append(f"{label}.project.{field}: expected an http(s) URL")
        if not isinstance(project.get("license"), str) or not project["license"].strip():
            errors.append(f"{label}.project.license: expected a non-empty string")

    deployment = card.get("deployment", [])
    if not isinstance(deployment, list) or any(
        item not in VALID_DEPLOYMENTS for item in deployment
    ):
        errors.append(f"{label}.deployment: contains an invalid deployment type")

    validate_capability_map(card.get("capabilities"), f"{label}.capabilities", errors)
    validate_capability_map(
        card.get("enterprise_controls"),
        f"{label}.enterprise_controls",
        errors,
    )

    claims = card.get("claims")
    if not isinstance(claims, list):
        errors.append(f"{label}.claims: expected an array")
    else:
        claim_ids: set[str] = set()
        for index, claim in enumerate(claims):
            path = f"{label}.claims[{index}]"
            if not isinstance(claim, dict):
                errors.append(f"{path}: expected an object")
                continue
            claim_id = claim.get("id")
            if not isinstance(claim_id, str) or not SLUG.fullmatch(claim_id):
                errors.append(f"{path}.id: invalid claim id")
            elif claim_id in claim_ids:
                errors.append(f"{path}.id: duplicate claim id {claim_id!r}")
            else:
                claim_ids.add(claim_id)
            if not isinstance(claim.get("statement"), str) or not claim["statement"].strip():
                errors.append(f"{path}.statement: expected a non-empty string")
            if claim.get("status") not in VALID_STATUSES:
                errors.append(f"{path}.status: invalid evidence status")
            validate_sources(claim.get("sources"), path, errors)
            if "verified_at" in claim and not is_date(claim["verified_at"]):
                errors.append(f"{path}.verified_at: expected YYYY-MM-DD")

    if not is_date(card.get("last_reviewed")):
        errors.append(f"{label}.last_reviewed: expected YYYY-MM-DD")

    return errors


def validate_catalog(catalog: Path = CATALOG) -> list[str]:
    errors: list[str] = []
    slugs: set[str] = set()
    for source in sorted(catalog.glob("*.json")):
        try:
            card = json.loads(source.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{source}: {exc}")
            continue
        errors.extend(validate_card(card, source))
        if isinstance(card, dict) and isinstance(card.get("slug"), str):
            if card["slug"] in slugs:
                errors.append(f"{source}: duplicate catalog slug {card['slug']!r}")
            slugs.add(card["slug"])
    return errors


def main() -> int:
    errors = validate_catalog()
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    count = len(list(CATALOG.glob("*.json")))
    print(f"Harness Atlas catalog valid: {count} card(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

