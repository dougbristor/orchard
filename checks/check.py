#!/usr/bin/env python3
# SPDX-License-Identifier: MIT · (c) 2026 Doug Bristor · https://github.com/dougbristor/orchard
"""One check per shipped part of this repository. Standard library only.

    python3 checks/check.py                       check the repository
    python3 checks/check.py --selftest            plant a fault for each check and require that check to catch it
    python3 checks/check.py --atoms DIR           check your own boot atoms (a folder of .md files)
    python3 checks/check.py --memory DIR          check your own memory folder (INDEX.md and one file per fact)
    python3 checks/check.py --handover FILE       check your own handover
    python3 checks/check.py --two-agents FILE     check your own copy of the two-agents page

The last four check only what you name; give several to check several. The first checks the layout of this repository
and will fail on any other folder.
"""
import re, shutil, sys, tempfile
from pathlib import Path


def read(p):
    return p.read_text(encoding='utf-8')


def front(text):
    m = re.match(r'^---\n(.*?)\n---\n(.*)$', text, re.S)
    if not m:
        return None, text
    meta = {}
    for line in m.group(1).split('\n'):
        k, sep, v = line.partition(':')
        if sep and re.match(r'^[a-z]+$', k):
            meta[k] = v.strip()
    return meta, m.group(2).strip()


def section(text, title):
    m = re.search(r'(?ms)^## %s[ \t]*\n(.*?)(?=^## |\Z)' % re.escape(title), text)
    return m.group(1).strip() if m else ''


def fence(text):
    m = re.search(r'(?s)```[a-z]*\n(.*?)\n```', text)
    return m.group(1) if m else ''


def fields(block):
    out = {}
    for line in block.split('\n'):
        k, sep, v = line.partition(':')
        if sep and v.strip():
            out[k.strip()] = v.strip()
    return out


def boot_atoms(root):
    return atoms_dir(root / 'starters/boot-atoms/atoms')


def atoms_dir(d):
    errs = []
    if not d.is_dir():
        raise FileNotFoundError(2, 'not a folder', str(d))
    atoms = sorted(d.glob('*.md'))
    if not atoms:
        errs.append('no atoms found')
    for a in atoms:
        meta, body = front(read(a))
        if meta is None:
            errs.append(f'{a.name}: no front matter')
            continue
        for k in ('when', 'why', 'since'):
            if not meta.get(k):
                errs.append(f'{a.name}: missing {k}')
        if meta.get('since') and not re.match(r'^\d{4}-\d{2}-\d{2}$', meta['since']):
            errs.append(f'{a.name}: since is not a date')
        if not 0 < len(body) <= 400:
            errs.append(f'{a.name}: body is {len(body)} characters, needs 1 to 400')
        if meta.get('why', '').endswith('.md') and not (a.parent / meta['why']).is_file():
            errs.append(f'{a.name}: why file not found')
    return errs


def memory(root):
    return memory_dir(root / 'starters/memory')


def memory_dir(d):
    errs = []
    index = read(d / 'INDEX.md')
    listed = re.findall(r'(?m)^- \[[^\]]+\]\(([^)]+\.md)\)', index)
    facts = sorted(p for p in d.glob('*.md') if p.name != 'INDEX.md')
    if not facts:
        errs.append('no fact files')
    for p in facts:
        meta, body = front(read(p))
        if meta is None:
            errs.append(f'{p.name}: no front matter')
            continue
        if meta.get('name') != p.stem:
            errs.append(f'{p.name}: name does not match the file name')
        if not meta.get('description'):
            errs.append(f'{p.name}: no description')
        if meta.get('type') not in ('user', 'feedback', 'project', 'reference'):
            errs.append(f'{p.name}: type must be user, feedback, project or reference')
        if listed.count(p.name) != 1:
            errs.append(f'{p.name}: listed {listed.count(p.name)} times in INDEX.md, needs 1')
    for name in listed:
        if not (d / name).is_file():
            errs.append(f'INDEX.md lists {name}, which is not there')
    return errs


OPEN = '- ? '
HANDOVER_SECTIONS = ('Current state', 'Open actions', 'Open decisions', 'Environment', 'Next step')


def handover(root):
    errs = handover_file(root / 'starters/HANDOVER.md')
    if OPEN.strip() not in section(read(root / 'starters/HANDOVER.md'), 'Open actions'):
        errs.append(f'Open actions does not say how an open action is marked ("{OPEN.strip()}")')
    return errs


def handover_file(p):
    """Every section is there and not empty; each list line under Open actions carries the open mark."""
    text = read(p)
    errs = [f'section missing or empty: {t}' for t in HANDOVER_SECTIONS if not section(text, t)]
    errs += [f'open action without the "{OPEN.strip()}" mark: {l}' for l in section(text, 'Open actions').split('\n')
             if l.startswith('- ') and not l.startswith(OPEN)]
    return errs


def memo_story(root):
    errs = []
    got = fields(fence(section(read(root / 'starters/memo.md'), 'Example')))
    errs += [f'memo example lacks {k}' for k in ('What', 'Why', 'How') if k not in got]
    lines = [l for l in fence(section(read(root / 'starters/story.md'), 'Example')).split('\n') if l.strip()]
    if not lines:
        errs.append('story has no example')
    errs += [f'story line has no mark: {l}' for l in lines if l[:2] not in ('+ ', '! ', '= ', '? ')]
    return errs


def boot_cooldown(root):
    errs, text = [], read(root / 'starters/boot-and-cooldown.md')
    for t in ('Boot', 'Cooldown'):
        nums = [int(n) for n in re.findall(r'(?m)^(\d+)\. ', section(text, t))]
        if not nums or nums != list(range(1, len(nums) + 1)):
            errs.append(f'{t}: steps must be numbered 1, 2, 3 and so on, found {nums}')
    return errs


def prompts(root):
    errs = []
    files = sorted(p for p in (root / 'prompts').glob('*.md') if p.name != 'README.md')
    if [p.name[:2] for p in files] != [f'{n:02d}' for n in range(1, 10)]:
        errs.append('expected prompts 01 to 09, one file each')
    index = read(root / 'prompts/README.md')
    for p in files:
        text = read(p)
        m = re.search(r'(?m)^Kind: (Task prompt|Standing rule)$', text)
        if not m:
            errs.append(f'{p.name}: Kind must be Task prompt or Standing rule')
        elif not re.search(r'\(%s\) \| %s \|' % (re.escape(p.name), m.group(1)), index):
            errs.append(f'{p.name}: not in prompts/README.md with the same kind')
        if not section(text, 'Prompt').startswith('> '):
            errs.append(f'{p.name}: no prompt text')
        if not section(text, 'You will know it worked when'):
            errs.append(f'{p.name}: does not say how you will know it worked')
    return errs


PATTERN_FIELDS = {
    'relay-notes.md': ('from', 'to', 'ask'),
    'authorisation-queue.md': ('what', 'why', 'size', 'how checked'),
    'staging-ledger.md': ('date', 'stage', 'changed', 'checked', 'owed'),
    'upload-drill.md': ('pre-copy', 'upload', 'read-back', 'planted fault', 'rollback'),
}


def patterns(root):
    errs, d = [], root / 'patterns'
    found = {p.name for p in d.glob('*.md')} - {'README.md'}
    if found != set(PATTERN_FIELDS):
        errs.append(f'pattern files differ from the checked list: {sorted(found ^ set(PATTERN_FIELDS))}')
    for name in sorted(found & set(PATTERN_FIELDS)):
        got = fields(fence(section(read(d / name), 'Example')))
        errs += [f'{name}: example lacks "{k}"' for k in PATTERN_FIELDS[name] if k not in got]
    return errs


def status(root):
    """Every row of the README parts table is shipped (with a link that exists) or intent (with no link)."""
    errs = []
    rows = re.findall(r'(?m)^\| (.+?) \| (.+?) \| (.+?) \|$', section(read(root / 'README.md'), 'The parts'))
    rows = [r for r in rows if r[0] != 'Part' and not set(r[0]) <= set('-')]
    if not rows:
        errs.append('no parts table found')
    for part, state, where in rows:
        links = re.findall(r'\]\(([^)]+)\)', where)
        if state == 'shipped':
            if not links or not all((root / l).exists() for l in links):
                errs.append(f'"{part}" is marked shipped without files that exist')
        elif state == 'intent':
            if links:
                errs.append(f'"{part}" is marked intent but links files')
        else:
            errs.append(f'"{part}": status must be shipped or intent, found "{state}"')
    return errs


def links(root):
    errs = []
    for p in root.rglob('*.md'):
        for l in re.findall(r'\]\(([^)\s]+)\)', read(p)):
            if re.match(r'^[a-z]+:', l):
                continue
            if not (p.parent / l.split('#')[0]).exists():
                errs.append(f'{p.relative_to(root)}: broken link {l}')
    return errs


RECREATE_STATUS = ('intent', 'shipped', 'retired')


def recreate(root):
    """Every prompt in recreate/ has a stamp, and the README's order table agrees with each stamp."""
    errs, d = [], root / 'recreate'
    order = section(read(d / 'README.md'), 'Order')
    if not order:
        return ['recreate/README.md has no Order table']
    rows = re.findall(r'(?m)^\| (\d\d) \| \[[^\]]+\]\(([^)]+)\) \| ([^|]+?) \| ([^|]+?) \|$', order)
    table = {f: (n, i, s) for n, f, i, s in rows}
    if len(table) != len(rows):
        errs.append('Order table lists a prompt more than once')
    receipts = read(root / 'RECEIPTS.md')
    ids = []
    for p in sorted(d.glob('[0-9][0-9]-*.md')):
        meta, body = front(read(p))
        if meta is None:
            errs.append(f'{p.name}: no stamp')
            continue
        errs += [f'{p.name}: stamp lacks {k}' for k in ('id', 'version', 'status', 'minder') if not meta.get(k)]
        pid, ver, st = meta.get('id', ''), meta.get('version', ''), meta.get('status', '')
        ids.append(pid)
        if pid and not re.match(r'^[A-Z0-9]+(-[A-Z0-9]+)*$', pid):
            errs.append(f'{p.name}: id must be capitals, digits and hyphens')
        if ver and not re.match(r'^\d+\.\d+\.\d+$', ver):
            errs.append(f'{p.name}: version must be major.minor.patch')
        if st and st not in RECREATE_STATUS:
            errs.append(f'{p.name}: status must be intent, shipped or retired, found "{st}"')
        if st == 'retired' and not meta.get('replaced'):
            errs.append(f'{p.name}: retired without replaced')
        if st == 'shipped' and not re.search(r'(?m)^## \d{4}-\d{2}-\d{2} · build · %s %s$' % (
                re.escape(pid), re.escape(ver)), receipts):
            errs.append(f'{p.name}: shipped, but RECEIPTS.md has no "build · {pid} {ver}" receipt')
        if st != 'retired':
            if 'plant' not in section(body, 'Check').lower():
                errs.append(f'{p.name}: no Check section that plants a fault')
            if not section(body, 'Done when'):
                errs.append(f'{p.name}: no Done when section')
        if p.name not in table:
            errs.append(f'{p.name}: not in the Order table')
        elif table[p.name] != (p.name[:2], pid, st):
            errs.append(f'{p.name}: Order table says {table[p.name]}, stamp says {(p.name[:2], pid, st)}')
    errs += [f'Order table lists {f}, which is not there' for f in table if not (d / f).is_file()]
    errs += [f'id {i} used twice' for i in sorted(set(ids)) if ids.count(i) > 1]
    return errs


TWO_AGENTS_SECTIONS = ('Folders', 'Role files', 'First messages', 'One note there and back', 'Where you look')


def two_agents(root):
    return two_agents_file(root / 'starters/two-agents.md')


def two_agents_file(p):
    """The page has its five sections, two role files and a note with from, to and ask."""
    text = read(p)
    errs = [f'section missing or empty: {t}' for t in TWO_AGENTS_SECTIONS if not section(text, t)]
    roles = re.findall(r'(?m)^role: .+$', section(text, 'Role files'))
    if len(roles) < 2:
        errs.append(f'Role files: needs a filled-in role for each of two agents, found {len(roles)}')
    got = fields(fence(section(text, 'One note there and back')))
    errs += [f'One note there and back: the note lacks "{k}"' for k in ('from', 'to', 'ask') if k not in got]
    return errs


def credit(root):
    """The licences and the README still name the person whose work this is."""
    errs = []
    if not re.search(r'(?m)^Copyright \(c\) \d{4} Doug Bristor <%s>$' % re.escape(PUBLIC), read(root / 'LICENSE')):
        errs.append('LICENSE: no "Copyright (c) <year> Doug Bristor <public address>" line')
    for name in ('README.md', 'checks/check.py'):
        if 'Doug Bristor' not in read(root / name):
            errs.append(f'{name}: does not name Doug Bristor')
    if not re.search(r'(?m)family-names: Bristor$', read(root / 'CITATION.cff')):
        errs.append('CITATION.cff: no author Bristor')
    return errs


# Written in pieces so that this file does not match itself.
PRIVATE = [('a home folder path', r'/(ho' r'me|Us' r'ers)/\w'), ('a local address', r'local' r'host|127\.0\.' r'0\.1'),
           ('an email address', r'[\w.+-]+@[\w-]+\.[A-Za-z]{2,}')]

# Doug's public address may appear anywhere; its dotted form only in .mailmap, which maps it to the first.
PUBLIC = 'dougbristor' '@gmail.com'
MAPPED = 'doug.bristor' '@gmail.com'


def private(root):
    errs = []
    for p in root.rglob('*'):
        if not p.is_file() or '.git' in p.relative_to(root).parts or '__pycache__' in p.parts:
            continue
        text = p.read_text(encoding='utf-8', errors='replace')
        allowed = {PUBLIC, MAPPED} if p.relative_to(root).as_posix() == '.mailmap' else {PUBLIC}
        errs += [f'{p.relative_to(root)}: contains {what}' for what, rx in PRIVATE
                 if any(m.group(0) not in allowed for m in re.finditer(rx, text))]
    return errs


CHECKS = {'boot atoms': boot_atoms, 'memory as files': memory, 'handover': handover, 'memo and story': memo_story,
          'boot and cooldown': boot_cooldown, 'prompts': prompts, 'patterns': patterns, 'parts status': status,
          'recreate': recreate, 'two agents': two_agents, 'links': links, 'nothing private': private,
          'credit': credit}

OWN = {'--atoms': ('boot atoms', atoms_dir), '--memory': ('memory as files', memory_dir),
       '--handover': ('handover', handover_file), '--two-agents': ('two agents', two_agents_file)}


def run(root, name, fn=None):
    try:
        return (fn or CHECKS[name])(root)
    except OSError as e:
        return [f'cannot read: {Path(str(e.filename)).name}']


def swap(path, old, new):
    def plant(root):
        p = root / path
        text = read(p)
        assert old in text, (path, old)
        p.write_text(text.replace(old, new, 1), encoding='utf-8')
    return plant


def add_bad_prompt(root):
    (root / 'recreate/99-planted.md').write_text(
        '---\nid: PLANTED\nversion: 1.0\nstatus: draft\nminder: nobody\n---\n# Planted\n', encoding='utf-8')


PLANTS = {
    'boot atoms': swap('starters/boot-atoms/atoms/check-can-fail.md', 'since: ', 'sinse: '),
    'memory as files': swap('starters/memory/INDEX.md', '- [Check before saying done](check-before-saying-done.md)', '- Check'),
    'handover': swap('starters/HANDOVER.md', '## Next step', '## Later'),
    'memo and story': swap('starters/memo.md', '\nWhy: ', '\nBecause: '),
    'boot and cooldown': swap('starters/boot-and-cooldown.md', '\n3. Read any new', '\n7. Read any new'),
    'prompts': swap('prompts/06-gate-the-irreversible.md', 'Kind: Standing rule', 'Kind: Rule'),
    'patterns': swap('patterns/upload-drill.md', '\nrollback: ', '\nundo: '),
    'parts status': swap('README.md', '| shipped |', '| done |'),
    'recreate': add_bad_prompt,
    'two agents': swap('starters/two-agents.md', '\nask: ', '\nplease: '),
    'links': swap('starters/README.md', '(HANDOVER.md)', '(HANDOVER-gone.md)'),
    'nothing private': swap('starters/memo.md', 'How: Added', 'How: In /ho' 'me/someone, added'),
    'credit': swap('LICENSE', 'Copyright (c) 2026 Doug Bristor ', 'Copyright (c) 2026 '),
}


def selftest(root):
    bad = 0
    for name in CHECKS:
        with tempfile.TemporaryDirectory() as t:
            copy = Path(t) / 'repo'
            shutil.copytree(root, copy, ignore=shutil.ignore_patterns('.git', '__pycache__'))
            before = run(copy, name)
            PLANTS[name](copy)
            after = run(copy, name)
        ok = not before and bool(after)
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {name}: clean copy {'passes' if not before else 'fails'}, "
              f"planted fault {'caught' if after else 'MISSED'}")
    print(f'selftest: {len(CHECKS) - bad}/{len(CHECKS)}')
    return 1 if bad else 0


def main(argv):
    own = []
    while argv and argv[0] in OWN:
        if len(argv) < 2:
            print(f'{argv[0]} needs a path')
            return 2
        own.append((argv[0], Path(argv[1])))
        argv = argv[2:]
    flags = [a for a in argv if a.startswith('-')]
    paths = [a for a in argv if not a.startswith('-')]
    if own and (flags or paths):
        print('give --atoms, --memory, --handover or --two-agents with their paths, and nothing else')
        return 2
    root = Path(paths[0] if paths else Path(__file__).resolve().parent.parent)
    if '--selftest' in flags:
        return selftest(root)
    if flags:
        print(__doc__)
        return 0 if flags[0] in ('-h', '--help') else 2
    total = 0
    todo = [(f'{OWN[flag][0]} ({path})', path, OWN[flag][1]) for flag, path in own] or \
           [(name, root, None) for name in CHECKS]
    for name, where, fn in todo:
        errs = run(where, name, fn)
        total += len(errs)
        print(f"{'ok  ' if not errs else 'FAIL'}  {name}")
        for e in errs:
            print('        ' + e)
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
