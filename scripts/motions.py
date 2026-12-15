"""Look up a motion in the local four-column index. Python 3, no packages."""
from pathlib import Path
import sys
import re

def find(queries):
    path = Path(__file__).resolve().parents[1] / 'references' / 'effects-index.md'
    for line in path.read_text(encoding='utf-8').splitlines():
        if not re.match(r'\| \[(TH|FX)-\d+', line):
            continue
        label, action, scene, note = [v.strip() for v in line[1:-1].split('|')]
        title, link = label[1:-1].split('](')
        location = link.removeprefix('../') if hasattr(str, 'removeprefix') else link[3:]
        row = ' '.join([title, action, scene, note]).casefold()
        if all((title.casefold().split()[0].startswith(term.casefold()) if re.fullmatch(r'(?:th|fx)-\d{3}(?:-[a-z]+)?', term, re.I)
                else term.casefold() in row) for term in queries):
            yield '\n'.join([title, action, '适用　' + scene, '注意　' + note, location])

if __name__ == '__main__':
    if set(sys.argv[1:]) & {'-h','--help'}:
        print('python3 scripts/motions.py TH-004  /  python3 scripts/motions.py 卡片 比较')
    else:
        print('\n\n'.join(find(sys.argv[1:])) or '没有匹配的动效。请试用更短的关键词。')
