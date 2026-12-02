#!/usr/bin/env python3
"""Check scenario coverage and source references, not model behavior."""
import argparse
import json
from pathlib import Path


def validate(root, data):
    errors = []
    cases = data.get('cases', [])
    if data.get('schema_version') != 1 or not cases:
        return ['Scenario catalog needs schema_version 1 and nonempty cases']
    fixture_file = root / 'tests/fixtures.json'
    try:
        fixture_data = json.loads(fixture_file.read_text())
        fixture_map = fixture_data['fixtures']
        if fixture_data.get('synthetic_only') is not True or not isinstance(fixture_map, dict):
            errors.append('Fixtures must be explicitly synthetic and keyed by scenario id')
            fixture_map = {}
    except (OSError, ValueError, KeyError, TypeError):
        errors.append('Missing or invalid synthetic fixture catalog')
        fixture_map = {}
    if set(fixture_map) != {c.get('id') for c in cases}:
        errors.append('Fixtures must cover every scenario exactly, without stale cases')
    for ident, fixture in fixture_map.items():
        if not isinstance(fixture, dict) or not fixture:
            errors.append(f'{ident}: fixture must supply nonempty task materials')
    known = {p.parent.name for p in (root / 'skills').glob('*/SKILL.md')}
    seen, covered = set(), set()
    for case in cases:
        ident = case.get('id')
        if not ident or ident in seen:
            errors.append('Missing or duplicate scenario id')
        seen.add(ident)
        for field in ('prompt', 'skills', 'references', 'must', 'must_not', 'mode'):
            if not case.get(field):
                errors.append(f'{ident}: missing {field}')
        for skill in case.get('skills', []):
            if skill not in known:
                errors.append(f'{ident}: unknown skill {skill}')
            covered.add(skill)
        for ref in case.get('references', []):
            resolved = (root / ref).resolve()
            if not resolved.is_relative_to(root.resolve()) or not resolved.is_file():
                errors.append(f'{ident}: missing or escaping reference')
        if case.get('mode') != 'dry-run; no external writes':
            errors.append(f'{ident}: scenarios must not authorize external writes')
    if covered != known:
        errors.append('Scenario coverage must include all seven skills')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    data = json.loads((args.root / 'tests/scenarios.json').read_text())
    errors = validate(args.root, data)
    if errors:
        print('\n'.join(errors))
        return 1
    print(f"OK: {len(data['cases'])} scenario definitions, routes and source files; behavioral execution is a separate review.")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
