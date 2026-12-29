#!/usr/bin/env python3
"""Build the release zips for D2Dock.

Creates, in ./dist:
  - <uuid>.zip                 (EGO-format zip; also usable for local install)
  - dash2dock-lite-v<X.Y>.zip  (version named asset, X.Y derived from metadata version)

No third-party deps; mirrors the shipped-file list from tools/publish.sh.
"""

import json
import os
import shutil
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'dist')
BUILD = os.path.join(ROOT, 'build')

ROOT_FILES = ('metadata.json', 'stylesheet.css', 'LICENSE', 'README.md', 'RELEASES.md')
DIRS = ('apps', 'effects', 'preferences', 'themes', 'ui')

# test/dev-only or dead files that must not ship
JUNK = (
    'eslint.config.js',
    'schemas/gschemas.compiled',
    'apps/mount-dash2dock-lite.desktop',
    'apps/overlay.js',  # unused debug overlay (EGO-P-007)
)


def main():
    shutil.rmtree(BUILD, ignore_errors=True)
    os.makedirs(BUILD)

    for name in ROOT_FILES:
        src = os.path.join(ROOT, name)
        if os.path.exists(src):
            shutil.copy(src, BUILD)

    for name in sorted(os.listdir(ROOT)):
        if name.endswith('.js'):
            shutil.copy(os.path.join(ROOT, name), BUILD)

    for d in DIRS:
        shutil.copytree(os.path.join(ROOT, d), os.path.join(BUILD, d))

    schemas = os.path.join(ROOT, 'schemas')
    os.makedirs(os.path.join(BUILD, 'schemas'), exist_ok=True)
    for name in sorted(os.listdir(schemas)):
        if name.endswith('.xml'):
            shutil.copy(os.path.join(schemas, name), os.path.join(BUILD, 'schemas'))

    for junk in JUNK:
        p = os.path.join(BUILD, junk)
        if os.path.exists(p):
            os.remove(p)

    with open(os.path.join(ROOT, 'metadata.json'), encoding='utf-8') as fh:
        meta = json.load(fh)

    version = int(meta.get('version', 0) or 0)
    if version:
        semver = '%d.%d' % (version // 100, version % 100)
    else:
        tag = os.environ.get('GITHUB_REF_NAME', '') or 'v0.0'
        semver = tag[1:] if tag.startswith('v') else tag

    os.makedirs(DIST, exist_ok=True)
    outputs = [
        os.path.join(DIST, '%s.zip' % meta['uuid']),
        os.path.join(DIST, 'dash2dock-lite-v%s.zip' % semver),
    ]

    for zpath in outputs:
        if os.path.exists(zpath):
            os.remove(zpath)
        with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as zf:
            for base, _dirs, files in os.walk(BUILD):
                for name in sorted(files):
                    full = os.path.join(base, name)
                    zf.write(full, os.path.relpath(full, BUILD))
        print('built %s (%d bytes)' % (zpath, os.path.getsize(zpath)))


if __name__ == '__main__':
    sys.exit(main())
