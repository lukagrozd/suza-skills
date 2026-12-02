#!/usr/bin/env python3
"""Prepare isolated, rubric-free public package and synthetic dry-run inputs."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile
import wave

ROOT = Path(__file__).resolve().parents[1]


def prepare(output, revision='HEAD', working_tree=False):
    if output.exists():
        raise ValueError('Use a new output directory to preserve previous evidence')
    cases = json.loads((ROOT / 'tests/scenarios.json').read_text())['cases']
    fixtures = json.loads((ROOT / 'tests/fixtures.json').read_text())
    if fixtures.get('synthetic_only') is not True or set(fixtures['fixtures']) != {c['id'] for c in cases}:
        raise ValueError('Synthetic fixtures must cover every scenario exactly')
    output.mkdir(parents=True)
    revision_id = subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', revision]).decode().strip()
    package = output / 'package'
    if working_tree:
        import shutil
        shutil.copytree(ROOT / 'skills', package / 'skills', ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        for name in ('AGENTS.md', 'README.md'):
            shutil.copy2(ROOT / name, package / name)
    else:
        raw = subprocess.check_output(['git', '-C', str(ROOT), 'archive', revision_id, 'AGENTS.md', 'README.md', 'skills'])
        with tarfile.open(fileobj=io.BytesIO(raw)) as source:
            source.extractall(package, filter='data')
    hashes = {str(p.relative_to(package)): hashlib.sha256(p.read_bytes()).hexdigest() for p in package.rglob('*') if p.is_file()}
    for case in cases:
        folder = output / case['id']
        folder.mkdir()
        (folder / 'out').mkdir()
        (folder / 'prompt.txt').write_text(case['prompt'] + '\n')
        (folder / 'fixture.json').write_text(json.dumps(fixtures['fixtures'][case['id']], indent=2) + '\n')
        if case['id'] == 'records-drive':
            audio = folder / 'audio'; audio.mkdir()
            for track in fixtures['fixtures'][case['id']]['tracks']:
                with wave.open(str(audio / f'Test Artist - {track} (Original Mix) MASTERED.wav'), 'wb') as wav:
                    wav.setnchannels(2); wav.setsampwidth(2); wav.setframerate(44100)
                    wav.writeframes(b'\0\0\0\0' * 4410)
    (output / 'run-metadata.json').write_text(json.dumps({'base_commit': revision_id, 'working_tree': working_tree, 'package_sha256': hashes, 'case_ids': [c['id'] for c in cases], 'input_catalog_sha256': hashlib.sha256((ROOT / 'tests/fixtures.json').read_bytes()).hexdigest(), 'prompt_catalog_sha256': hashlib.sha256((ROOT / 'tests/scenarios.json').read_bytes()).hexdigest(), 'test_mode': 'isolated synthetic dry-run; expected rubrics not exported'}, indent=2) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--revision', default='HEAD')
    parser.add_argument('--working-tree', action='store_true')
    args = parser.parse_args()
    prepare(args.output.resolve(), args.revision, args.working_tree)
    print('Prepared isolated test inputs. Start fresh agents without parent history; do not expose tests/scenarios.json to them.')


if __name__ == '__main__':
    main()
