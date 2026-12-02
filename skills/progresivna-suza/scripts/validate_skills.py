#!/usr/bin/env python3
"""Validate the complete local Suza skill set without network access.

Usage: python3 skills/progresivna-suza/scripts/validate_skills.py
Uses PyYAML if installed, otherwise Ruby's standard-library YAML parser.
"""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {'progresivna-suza', 'suza-records', 'suza-tales', 'suza-editorial',
            'suza-social-design', 'suza-web-studio', 'suza-events'}


def yaml_load(text):
    try:
        import yaml
    except ImportError:
        ruby = shutil.which('ruby')
        if not ruby:
            raise RuntimeError('YAML validation requires PyYAML or Ruby.')
        result = subprocess.run(
            [ruby, '-ryaml', '-rjson', '-e',
             'puts JSON.generate(YAML.safe_load(STDIN.read))'],
            input=text, text=True, capture_output=True, check=True)
        return json.loads(result.stdout)
    try:
        return yaml.safe_load(text)
    except yaml.YAMLError as exc:
        raise ValueError('Invalid YAML syntax') from exc


def main():
    global ROOT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT.parent, help='Repository snapshot to validate')
    args = parser.parse_args()
    ROOT = args.root.resolve() / 'skills'
    errors = []
    links = 0
    for name in sorted(EXPECTED):
        entry = ROOT / name / 'SKILL.md'
        try:
            text = entry.read_text()
            match = re.match(r'^---\n(.*?)\n---(?:\n|$)', text, re.S)
            if not match:
                raise ValueError('Missing YAML frontmatter')
            data = yaml_load(match[1])
            if not isinstance(data, dict):
                raise ValueError('Frontmatter must be a mapping')
            if data.get('name') != name:
                raise ValueError('Skill name does not match directory')
            if not isinstance(data.get('description'), str) or not data['description'].strip():
                raise ValueError('Missing description')
            if '[TODO' in text:
                raise ValueError('Unfinished scaffold')
            ui = yaml_load((entry.parent / 'agents/openai.yaml').read_text())['interface']
            if not 25 <= len(ui['short_description']) <= 64:
                raise ValueError('UI description must be 25–64 characters')
            if f'${name}' not in ui['default_prompt']:
                raise ValueError('UI prompt must invoke its own skill')
        except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.CalledProcessError) as exc:
            errors.append(f'{entry}: {exc}')
    markdown = [ROOT.parent / 'README.md', ROOT.parent / 'AGENTS.md']
    markdown += list((ROOT.parent / 'tests').rglob('*.md'))
    for folder in sorted(EXPECTED):
        markdown += list((ROOT / folder).rglob('*.md'))
    for path in markdown:
        if not path.is_file():
            errors.append(f'Missing package document: {path}')
            continue
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if re.match(r'^[a-zA-Z][\w+.-]*:', target):
                continue
            relative, _, anchor = target.partition('#')
            destination = path.parent / relative if relative else path
            if not destination.exists():
                errors.append(f'{path.relative_to(ROOT.parent)}: missing {relative}')
            elif anchor and destination.suffix == '.md':
                headings = []
                counts = {}
                for heading in re.findall(r'^#{1,6}\s+(.+)', destination.read_text(), re.M):
                    slug = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
                    count = counts.get(slug, 0)
                    counts[slug] = count + 1
                    headings.append(slug + (f'-{count}' if count else ''))
                if unquote(anchor) not in headings:
                    errors.append(f'{path.relative_to(ROOT.parent)}: missing section {target}')
            links += 1
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'OK: {len(EXPECTED)} skills; YAML, UI metadata and {links} package file/section links checked.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
