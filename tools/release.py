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


def assets():
    names = [f.stem+'.zip' for f in sorted((ROOT/'roles').glob('*.md'))]
    if [n[:2] for n in names] != [f'{i:02d}' for i in range(1,13)]:
        raise ValueError('Expected role IDs 01 to 12')
    return names + ['oscar-bookkeeper.zip', 'all-roles.zip', 'picker.zip']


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
            shutil.copyfile(ROOT/'downloads'/name, out/name)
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
            if (Path(tmp)/name).read_bytes() != (ROOT/'downloads'/name).read_bytes():
                raise SystemExit(f'Asset mismatch for {name}')
    (ROOT/'tools/download-release.txt').write_text(args.tag+'\n')
    subprocess.run(['python3','tools/build.py'], cwd=ROOT, check=True)
    print('Review README.md and tools/download-release.txt in a PR before merging.')


if __name__ == '__main__':
    main()
