"""Validate public source, offline behavior and publication hygiene.

Python 3.9+, standard library only. No network requests are made.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/ui-design-handbook'
SKIP_DIRS = {'.git', 'dist', '__pycache__', '.venv', 'node_modules'}
TEXT_SUFFIXES = {'.md', '.json', '.yaml', '.yml', '.svg', '.py'}
ROOT_DOTFILES = {'.gitignore', '.gitattributes', '.editorconfig'}
PRIVATE_PATTERNS = {
    'absolute workstation path': r'(?i)(?<![a-z0-9])[a-z]:[\\/](?!/)|/(?:Users|home)/[a-z0-9_.-]+',
    'email address': r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b',
    'private account identifier': r'\b(?:plugins|pluginrel|connector|asdk_app)_[a-zA-Z0-9_]{12,}',
    'embedded URL credentials': r'https?://[^\s/:]+:[^\s/@]+@',
    'access token': r'\b(?:gh[pousr]_[a-zA-Z0-9]{20,}|github_pat_[a-zA-Z0-9_]{20,}|AKIA[A-Z0-9]{16}|sk-(?:proj-|live-)?[a-zA-Z0-9_-]{20,})',
    'private key': r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source_files():
    for path in sorted(ROOT.rglob('*')):
        relative = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in relative.parts):
            continue
        require(not path.is_symlink(), 'Symlink in source: ' + relative.as_posix())
        if path.is_file():
            yield path


def validate_webp(path):
    data = path.read_bytes()
    require(data[:4] == b'RIFF' and data[8:12] == b'WEBP', 'Invalid WebP: ' + path.name)
    require(int.from_bytes(data[4:8], 'little') + 8 == len(data), 'WebP length: ' + path.name)
    offset = 12
    while offset + 8 <= len(data):
        tag = data[offset:offset + 4]
        size = int.from_bytes(data[offset + 4:offset + 8], 'little')
        require(tag in {b'VP8 ', b'VP8L', b'VP8X', b'ALPH'}, 'Unexpected image chunk: ' + path.name)
        if tag == b'VP8X':
            require(size >= 10 and not data[offset + 8] & 0x2c, 'WebP metadata flags: ' + path.name)
        offset += 8 + size + size % 2
    require(offset == len(data), 'Trailing WebP bytes: ' + path.name)


def local_link(origin, link):
    parsed = urlsplit(link)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return
    target = (origin.parent / unquote(parsed.path)).resolve()
    require(ROOT == target or ROOT in target.parents, 'Link escapes repository: ' + origin.name)
    require(target.exists(), 'Broken local link in ' + origin.relative_to(ROOT).as_posix() + ': ' + link)


def validate_files():
    count = images = js_count = 0
    node = shutil.which('node')
    forbidden_names = {'.env', '.aws', '.ssh', '.codex', '.agents', '.vscode', '.idea'}
    for path in source_files():
        relative = path.relative_to(ROOT)
        require(not forbidden_names.intersection(relative.parts), 'Private configuration: ' + relative.as_posix())
        require('receipt' not in path.name.lower(), 'Account receipt in public source')
        count += 1
        if path.suffix == '.webp':
            validate_webp(path)
            images += 1
            continue
        require(path.suffix in TEXT_SUFFIXES | {'.html'} or path.name in ROOT_DOTFILES | {'LICENSE'},
                'Unexpected file type: ' + relative.as_posix())
        text = path.read_text(encoding='utf-8')
        for category, pattern in PRIVATE_PATTERNS.items():
            require(re.search(pattern, text) is None, category + ' detected in ' + relative.as_posix())
        if path.suffix == '.json':
            json.loads(text)
        elif path.suffix == '.py':
            compile(text, relative.as_posix(), 'exec')
        elif path.suffix == '.md':
            for link in re.findall(r'\]\(([^\s)]+)\)', text):
                local_link(path, link.strip('<>'))
        elif path.suffix == '.svg':
            element = ET.fromstring(text)
            require(not any(e.tag.rsplit('}', 1)[-1] in {'metadata', 'script', 'foreignObject'}
                            for e in element.iter()), 'Unexpected SVG content')
        elif path.suffix == '.html':
            for link in re.findall(r'(?:href|src)=[\"\']([^\"\']+)', text):
                local_link(path, link)
            for script in re.findall(r'<script\b[^>]*>(.*?)</script>', text, flags=re.S | re.I):
                if node:
                    result = subprocess.run([node, '--check'], input=script, text=True, encoding='utf-8',
                                            capture_output=True)
                    require(result.returncode == 0, 'JavaScript syntax in ' + relative.as_posix())
                    js_count += 1
    return {'files': count, 'metadata_free_webp': images, 'javascript_blocks_checked': js_count,
            'node_available': bool(node)}


def validate_manifest():
    manifest = json.loads((ROOT / 'plugin.json').read_text(encoding='utf-8'))
    require(manifest['$schema'] == 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json', 'Manifest schema')
    require(manifest['name'] == 'ui-design-handbook', 'Plugin identity')
    require(re.fullmatch(r'\d+\.\d+\.\d+', manifest['version']), 'Manifest version')
    require(manifest['license'] == 'LicenseRef-Free-Use-No-Resale-1.0', 'Manifest license')
    interface = manifest['extensions']['com.openai']['interface']
    require(interface['displayName'] == '32 UI Design Styles', 'Display name')
    require(0 < len(interface['shortDescription']) <= 30, 'Subtitle length')
    require(interface['category'] == 'Developer Tools', 'Category')
    require(interface['capabilities'] == [], 'Unexpected capabilities')
    for name in ['logo', 'composerIcon']:
        local_link(ROOT / 'plugin.json', interface[name])
    frontmatter = (SKILL / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)
    require(len(frontmatter) == 3 and 'name: ui-design-handbook' in frontmatter[1]
            and 'description:' in frontmatter[1], 'Skill frontmatter')
    agent_text = (SKILL / 'agents/openai.yaml').read_text(encoding='utf-8')
    require('display_name: "32 UI Design Styles"' in agent_text
            and 'allow_implicit_invocation: true' in agent_text, 'Skill metadata')


def validate_helper():
    spec = importlib.util.spec_from_file_location('handbook', SKILL / 'scripts/handbook.py')
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    data = helper.verify()
    for profile in helper.CATALOG['styles']:
        require(helper.resolve(str(profile['id'])) == profile, 'Profile resolution')
        for palette in ['A', 'B']:
            exported = helper.tokens(profile, palette)
            require(exported['source_roles'] == profile['palettes'][palette]['roles'], 'Token fidelity')
            output = helper.example(profile, palette)
            require('<html' in output and '</html>' in output, 'Generated example')
            for role, color in exported['source_roles'].items():
                require('--' + role + ': ' + color + ';' in output, 'Generated palette fidelity')
    require(helper.contrast('#000000', '#FFFFFF') == 21, 'Contrast baseline')
    with tempfile.TemporaryDirectory() as temporary:
        output = Path(temporary) / 'example.html'
        command = [sys.executable, '-X', 'utf8', str(SKILL / 'scripts/handbook.py'),
                   'example', '--style', '25', '--palette', 'B', '--out', str(output)]
        generated = subprocess.run(command, capture_output=True)
        require(generated.returncode == 0, 'Example CLI generation')
        previous = output.read_bytes()
        refused = subprocess.run(command, capture_output=True)
        require(refused.returncode == 2 and output.read_bytes() == previous, 'Overwrite protection')
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-node', action='store_true')
    args = parser.parse_args()
    validate_manifest()
    files = validate_files()
    require(not args.require_node or files['node_available'], 'Node.js is required for this validation run')
    report = {'source': files, 'helper': validate_helper(),
              'privacy_patterns': 'no matches', 'image_metadata': 'no embedded metadata chunks',
              'limits': 'Pattern checks and integrity checks do not certify complete privacy or accessibility.'}
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, AssertionError) as error:
        sys.exit('Validation failed: ' + str(error))
