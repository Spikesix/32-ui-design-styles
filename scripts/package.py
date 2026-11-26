"""Build a deterministic plugin ZIP from an explicit source allowlist.

Python 3.9+, standard library only. No Git data, credentials or repository
development files are included. Validate the source before running this script.
"""
import hashlib
import json
from pathlib import Path
import sys
import zipfile

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {'.md', '.json', '.yaml', '.yml', '.html', '.svg', '.webp', '.py'}


def main():
    manifest = json.loads((ROOT / 'plugin.json').read_text(encoding='utf-8'))
    name, version = manifest['name'], manifest['version']
    files = [ROOT / name for name in ['plugin.json', 'LICENSE', 'README.md', 'CONTRIBUTING.md', 'CHANGELOG.md']]
    files += sorted(path for directory in ['skills', 'assets', 'docs', 'scripts']
                    for path in (ROOT / directory).rglob('*')
                    if path.is_file() and '__pycache__' not in path.parts)
    for path in files:
        if path.is_symlink() or (path.suffix not in ALLOWED and path.name != 'LICENSE'):
            raise ValueError('Unexpected distribution input: ' + path.relative_to(ROOT).as_posix())
    dist = ROOT / 'dist'
    dist.mkdir(exist_ok=True)
    archive = dist / (name + '-' + version + '.zip')
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as bundle:
        for path in sorted(files):
            # Fixed timestamps and neutral permissions avoid leaking workstation metadata.
            info = zipfile.ZipInfo(name + '/' + path.relative_to(ROOT).as_posix(), (2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, path.read_bytes(), compresslevel=9)
    with zipfile.ZipFile(archive) as bundle:
        if bundle.testzip() is not None or bundle.comment:
            raise ValueError('Archive verification failed')
        if not all(item.filename.startswith(name + '/') and not item.extra and not item.comment
                   for item in bundle.infolist()):
            raise ValueError('Unexpected archive metadata')
        if sum(item.endswith('/SKILL.md') for item in bundle.namelist()) != 1:
            raise ValueError('Expected one packaged skill')
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (dist / 'SHA256SUMS.txt').write_text(digest + '  ' + archive.name + '\n', encoding='utf-8')
    print(json.dumps({'archive': archive.relative_to(ROOT).as_posix(), 'files': len(files),
                      'bytes': archive.stat().st_size, 'sha256': digest}, indent=2))


if __name__ == '__main__':
    main()
