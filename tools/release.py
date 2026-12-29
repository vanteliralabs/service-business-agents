"""Stage the existing reviewed ZIPs, or verify published assets and switch README links."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REPO = 'vanteliralabs/service-business-agents'
TAG = r'agents-v[0-9]+\.[0-9]+\.[0-9]+'


def download_root(raw):
    tag_path = ROOT / 'tools/download-release.txt'
    if not tag_path.exists():
        return raw
    tag = tag_path.read_text().strip()
    if not re.fullmatch(TAG, tag):
        raise ValueError('Invalid release tag')
    return f'https://github.com/{REPO}/releases/download/{tag}/'


KITS = ROOT / 'downloads/by-role'


LANGS = ('en','fr','es')


def catalog(lang='en'):
    if lang not in LANGS:
        raise ValueError('Unknown edition')
    if lang=='en':
        data = json.loads((ROOT / 'tools/downloads.json').read_text(encoding='utf-8'))
    else:
        data = json.loads((ROOT/'locales'/lang/'catalog.json').read_text(encoding='utf-8'))
        if [r['id'] for r in data['roles']] != [f'{i:02d}' for i in range(1,13)]:
            raise ValueError('Check localized role IDs and order')
        data['roles']={r['id']:{k:r[k] for k in ('file','short')} for r in data['roles']}
    roles, packs = data['roles'], data['packs']
    if sorted(roles) != [f'{i:02d}' for i in range(1,13)] or set(packs) != {'all', 'picker', 'oscar'}:
        raise ValueError('Expected roles 01 to 12 and three shared downloads')
    for key, role in roles.items():
        if not role['file'].startswith(key+'-') or not re.fullmatch(r'[a-z]+(-[a-z]+)*', role['short']):
            raise ValueError(f'Invalid download label for role {key}')
    labels = [r['short'] for r in roles.values()]
    if len(set(labels)) != 12 or len('ai-team_' + '_'.join(labels) + '.zip') > 200:
        raise ValueError('Use short, distinct labels for custom ZIPs')
    names = [r['file'] for r in roles.values()] + list(packs.values())
    if len(set(names)) != 15 or not all(re.fullmatch(r'[a-z0-9-]+[.]zip', name) for name in names):
        raise ValueError('Use 15 distinct, safe filenames')
    return data


def assets():
    result=[]
    for lang in LANGS:
        data=catalog(lang)
        files=[role['file'] for role in data['roles'].values()] + list(data['packs'].values())
        if lang!='en' and not all(s.endswith('-'+lang+'.zip') for s in files):
            raise ValueError('Incorrect language suffix')
        result.extend(files)
    if len(set(result))!=45:
        raise ValueError('Expected 45 unique downloads')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['stage', 'activate'])
    parser.add_argument('tag')
    args = parser.parse_args()
    if not re.fullmatch(TAG, args.tag):
        parser.error('Use agents-vX.Y.Z')
    subprocess.run(['python3', 'tools/build.py', '--check'], cwd=ROOT, check=True)
    names = assets()
    if args.action == 'stage':
        import shutil
        out = ROOT/'release-assets'
        out.mkdir(exist_ok=False)
        for name in names:
            shutil.copyfile(KITS/name, out/name)
        print(f'Staged {len(names)} public ZIPs for {args.tag}.')
        return

    # Only switch links after the public release exists and every byte matches.
    def gh(*argv):
        return subprocess.check_output(['gh','release',*argv,'--repo',REPO], cwd=ROOT)
    info = json.loads(gh('view',args.tag,'--json','isDraft,isPrerelease,assets'))
    if info['isDraft'] or info['isPrerelease'] or sorted(a['name'] for a in info['assets']) != sorted(names):
        raise SystemExit('Expected the complete published release')
    with tempfile.TemporaryDirectory() as tmp:
        gh('download',args.tag,'--dir',tmp,'--pattern','*.zip')
        for name in names:
            if (Path(tmp)/name).read_bytes() != (KITS/name).read_bytes():
                raise SystemExit(f'Asset mismatch for {name}')
    (ROOT/'tools/download-release.txt').write_text(args.tag+'\n')
    subprocess.run(['python3','tools/build.py'], cwd=ROOT, check=True)
    print('Review README.md and tools/download-release.txt in a PR before merging.')


if __name__ == '__main__':
    main()
