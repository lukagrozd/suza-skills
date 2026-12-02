#!/usr/bin/env python3
"""Validate the exact public snapshot, without printing matched sensitive values."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_CONTACTS = {'records@progresivnasuza.com', 'progresivnasuza@gmail.com', 'contact@cidincmastering.com'}
TEXT_SUFFIXES = {'.md', '.py', '.json', '.jsonl', '.yaml', '.yml', '.html', '.svg', '.txt', '.sh'}
FORBIDDEN_ROOTS = {'private', 'output'}
RULES = {
    'private SoundCloud access link': re.compile(r'https?://[^\s<>]*soundcloud\.com/[^\s<>]*(?:/s-[A-Za-z0-9]{6,}|[?&]secret_token=)[^\s<>]*', re.I),
    'mailbox link': re.compile(r'https?://mail\.google\.com/[^\s<>]+', re.I),
    'private source URL': re.compile(r'https?://(?:drive\.google\.com/|docs\.google\.com/(?:spreadsheets|document|presentation)/|studio\.youtube\.com/|soundsystem\.protonradio\.com/|(?:www\.)?canva\.com/design/|(?:www\.)?figma\.com/(?:design|file)/)[^\s<>]+', re.I),
    'private message identifier': re.compile(r'\b(?:[0-9a-f]{16}|r-\d{12,})\b'),
    'private key': re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    'credential value': re.compile(r'''(?i)\b(?:api_key|access_token|refresh_token|password)\s*[:=]\s*["'][A-Za-z0-9_./+\-=]{16,}["']'''),
    'financial amount requiring private storage': re.compile(r'\b(?:USD|EUR)\s+[\d][\d,.]*|[€$]\s*\d', re.I),
}
EMAIL = re.compile(r'[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}')


def findings(text):
    result = []
    for line_no, line in enumerate(text.splitlines(), 1):
        for label, pattern in RULES.items():
            if pattern.search(line):
                result.append((line_no, label))
        for email in EMAIL.findall(line):
            if email not in PUBLIC_CONTACTS and not email.endswith('@progresivnasuza.com') and not email.endswith(('@example.invalid', '@example.com')):
                result.append((line_no, 'unreviewed contact address'))
    return result


def tracked_paths(root):
    return subprocess.check_output(['git', '-C', str(root), 'ls-files', '-z']).decode().split('\0')[:-1]


def scan(root, paths):
    errors = []
    config = root / 'scripts/privacy-exceptions.json'
    exceptions = json.loads(config.read_text()) if config.exists() else []
    used = set()
    for name in paths:
        p = Path(name)
        if p.parts[0] in FORBIDDEN_ROOTS or p.name.startswith('.env'):
            errors.append(f'{name}: private operational file is tracked')
            continue
        source = root / p
        if not source.is_file():
            errors.append(f'{name}: missing tracked file')
            continue
        if p.suffix not in TEXT_SUFFIXES:
            continue  # Binary assets need human review; this is not a binary-content privacy guarantee.
        try:
            data = source.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            errors.append(f'{name}: expected UTF-8 text')
            continue
        lines = data.splitlines()
        for line, kind in findings(data):
            digest = hashlib.sha256(lines[line - 1].encode()).hexdigest()
            matched = next((i for i, item in enumerate(exceptions) if item.get('path') == name and item.get('sha256') == digest and item.get('rule') == kind and item.get('reason')), None)
            if matched is None:
                errors.append(f'{name}:{line}: {kind}')
            else:
                used.add(matched)
    errors.extend('privacy-exceptions.json: stale or unused exception; re-review it' for i in range(len(exceptions)) if i not in used)
    return errors


def check(root, paths):
    errors = scan(root, paths)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    command = [sys.executable, str(root / 'skills/progresivna-suza/scripts/validate_skills.py'), '--root', str(root)]
    if subprocess.run(command).returncode:
        return 1
    scenario = root / 'tests/scenarios.json'
    if scenario.exists() and subprocess.run([sys.executable, str(root / 'scripts/check_scenarios.py'), '--root', str(root)]).returncode:
        return 1
    print(f'OK: public text scan ({len(paths)} tracked files). Review binary assets and semantic privacy separately.')
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--committed', nargs='?', const='HEAD', help='Check a committed revision (default HEAD)')
    parser.add_argument('--staged', action='store_true', help='Check index contents, not unstaged working files')
    args = parser.parse_args()
    paths = tracked_paths(ROOT)
    if args.staged and args.committed:
        parser.error('Choose staged or committed mode')
    if args.committed:
        with tempfile.TemporaryDirectory(prefix='suza-public-head-') as tmp:
            # Export HEAD through Git, preserving ignored local operational files untouched.
            import tarfile
            import io
            revision = subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', '--verify', args.committed + '^{commit}']).decode().strip()
            raw = subprocess.check_output(['git', '-C', str(ROOT), 'archive', revision])
            with tarfile.open(fileobj=io.BytesIO(raw)) as archive:
                archive.extractall(tmp, filter='data')
            paths = subprocess.check_output(['git', '-C', str(ROOT), 'ls-tree', '-r', '--name-only', revision]).decode().splitlines()
            return check(Path(tmp), paths)
    if args.staged:
        with tempfile.TemporaryDirectory(prefix='suza-public-index-') as tmp:
            subprocess.run(['git', '-C', str(ROOT), 'checkout-index', '--all', '--prefix', tmp + '/'], check=True)
            return check(Path(tmp), paths)
    return check(ROOT, paths)


if __name__ == '__main__':
    raise SystemExit(main())
