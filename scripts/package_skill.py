#!/usr/bin/env python3
"""Validate portable skill dependencies and optionally produce an allowlisted ZIP."""
import argparse, ast, json, re, zipfile
from pathlib import Path
from urllib.parse import unquote


def validate(root):
    root = root.resolve()
    manifest = json.loads((root / 'package.json').read_text())
    paths = manifest['runtime']
    if len(paths) != len(set(paths)):
        raise ValueError('Duplicate package entry')
    allowed = set(paths)
    for name in paths:
        rel = Path(name)
        if rel.is_absolute() or '..' in rel.parts:
            raise ValueError(f'Unsafe package path: {name}')
        p = root / rel
        if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(root):
            raise ValueError(f'Invalid package file: {name}')
        data = p.read_text()
        if ('/' + 'Users/') in data or ('/' + 'var/folders/') in data:
            raise ValueError(f'Host-specific path: {name}')
        if re.search(r'gh[pousr]_[A-Za-z0-9]{20,}', data):
            raise ValueError(f'Potential credential in {name}')
        if p.suffix == '.py':
            ast.parse(data)
        if p.suffix == '.json':
            json.loads(data)
        if p.suffix == '.md':
            for dest in re.findall(r'\]\(([^\n)]+)\)', data):
                dest = dest.strip('<>').split('#', 1)[0]
                if not dest or re.match(r'https?://', dest):
                    continue
                target = (p.parent / unquote(dest)).resolve()
                if not target.is_relative_to(root) or str(target.relative_to(root)) not in allowed:
                    raise ValueError(f'Unpackaged dependency: {name} -> {dest}')
    entry = (root / 'SKILL.md').read_text()
    if not entry.startswith('---\n') or f'name: {manifest["name"]}\n' not in entry:
        raise ValueError('Entrypoint/manifest name mismatch')
    # Budget is a project check, not an Agent Skills specification limit.
    if len(entry) > 6500:
        raise ValueError('Entrypoint exceeds the chosen 6500-character budget')
    return manifest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument('--output', type=Path)
    args = ap.parse_args()
    manifest = validate(args.root)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(args.output, 'x', compression=zipfile.ZIP_DEFLATED) as archive:
            for name in sorted(manifest['runtime']):
                archive.write(args.root / name, f'{manifest["name"]}/{name}')
    print(json.dumps({'name': manifest['name'], 'version': manifest['version'],
                      'files': len(manifest['runtime']),
                      'entrypoint_words': len((args.root / 'SKILL.md').read_text().split()),
                      'output': str(args.output) if args.output else None}, ensure_ascii=False))


if __name__ == '__main__':
    main()
