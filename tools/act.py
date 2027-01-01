#!/usr/bin/env python3
"""Everything about building an act that needs no thinking. See docs/akte/README.md.

  tools/act.py new <folder> <name>   puts akt.go and skills.json of the folder into the game
  tools/act.py art <branch> [places] merges the scripts of the artist, and the finished pictures of these places only
  tools/act.py brief <folder> <part> the whole order for one part: regeln, bilder, anzeige, abnahme
  tools/act.py check [fast|long]     every check of the repository, one line each. fast leaves out the web build and the long
                                     simulations, long adds the two that take a quarter of an hour (release does)
  tools/act.py fair [areas] [tune]   how the bots do there, with tune also the numbers that would be fair
  tools/act.py power <id> <n> [hp]   writes a power (and HP) of a foe into the design
  tools/act.py shots <act> [part]    pictures of everything in the act, as sheets in /tmp/act
  tools/act.py script <act>          every word of the act in the order in which one hears it
  tools/act.py words <folder> <act>  finds lines of the game that are not in the text file of the act
  tools/act.py worn [file ...]       worn words, props and sentences in new lines (or in story texts), see questions 11 and 12 in docs/text-qa.md
  tools/act.py release <words> [fix]  next version, dev, main, and waits until it is live; fix for a small repair (0.99.1),
                                     checked if the long check has just passed but for what was repaired and run again since

The output is short on purpose. Whole logs lie in /tmp/act.
"""
import collections, concurrent.futures as cf, glob, json, os, re, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS = '/tmp/act'                                                               # a second worktree, act21, has its own: /tmp/act/act21
if os.path.isfile(f'{ROOT}/.git'): LOGS += '/' + os.path.basename(ROOT)
DESIGN = f'{ROOT}/docs/skills/skills.json'
LONG = ['TestTurtlesAreNotTheBest', 'TestGemBalance']
SLOW = ['TestBalance', 'TestChallengesAreFair', 'TestNightsAreFair', 'TestDriftedAreasAreWinnable', 'TestActIsFair', 'TestActChallenges', 'TestDifficulties']
os.makedirs(LOGS, exist_ok=True)


def run(name, command, env=None, show=12):
    """Runs a command and says in one line how it went. What failed follows, nothing else."""
    start = time.time()
    p = subprocess.run(command, cwd=ROOT, shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env={**os.environ, **(env or {})})
    open(f'{LOGS}/{name.replace(" ", "_")}.log', 'w').write(p.stdout)
    good = p.returncode == 0
    lines = [f'{"ok  " if good else "FAIL"} {name}, {time.time() - start:.0f} s']
    if not good:
        bad = [l.rstrip()[:300] for l in p.stdout.splitlines() if l.strip() and not re.match(r'\s*(---|===|ok|PASS|FAIL|exit)', l)]
        lines += ['     ' + l.strip() for l in bad[:show]] + ([f'     ... {len(bad) - show} more in {LOGS}/{name.replace(" ", "_")}.log'] if len(bad) > show else [])
    print('\n'.join(lines), flush=True)
    return good


def together(jobs, at_once=4):
    with cf.ThreadPoolExecutor(at_once) as ex:
        return all([f.result() for f in [ex.submit(run, *j) for j in jobs]])


def design(): return json.load(open(DESIGN, encoding='utf-8'))


def save(d):
    with open(DESIGN, 'w', encoding='utf-8') as f: f.write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    return run('design', 'python3 docs/skills/validate.py && python3 art/skilldata.py docs/skills/skills.json')


def order(d):
    """The build order says for every set which words of the vocabulary are new with it. validate.py knows them."""
    for t in d['sets'][len(d['buildOrder']):]:
        d['buildOrder'].append(dict(step=len(d['buildOrder']) + 1, set=t['id'], rank=t.get('rank', 0), stages=10, supplies=9, newVocabulary=[], why='Nur Daten.'))


def new(folder, name):
    if not re.fullmatch('[a-z]+', name): sys.exit('the name of an act is one short word in small letters')
    src = open(f'{folder}/akt.go', encoding='utf-8').read()
    var = re.search(r'^var (\w+Act) = Act\{', src, re.M)
    if not var: sys.exit('akt.go has no "var ...Act = Act{"')
    shutil.copy(f'{folder}/akt.go', f'{ROOT}/core/content_{name}.go')
    acts = f'{ROOT}/core/acts.go'; s = open(acts).read()
    if var[1] not in s: open(acts, 'w').write(s.rstrip().removesuffix('}') + f'\t{var[1]},\n}}\n')
    d, more = design(), json.load(open(f'{folder}/skills.json', encoding='utf-8'))
    for kind in ('sets', 'skills'):
        at = {x['id']: i for i, x in enumerate(d[kind])}
        for x in more[kind]:
            if x['id'] in at: d[kind][at[x['id']]] = x
            else: d[kind].append(x)
    subprocess.run('git checkout -q HEAD -- core/testdata/keys.txt', shell=True, cwd=ROOT)  # keys of an earlier try would stay for ever
    order(d)
    good = save(d)
    for path, text in ((f'{ROOT}/art/act_{name}.py', ART), (f'{ROOT}/look_{name}.go', LOOK)):
        if not os.path.exists(path): open(path, 'w').write(text.replace('NAME', name))
    run('gofmt', f'gofmt -w core/content_{name}.go core/acts.go look_{name}.go')
    good = run('core builds', 'go vet ./core') and good
    good = good and run('keys', 'go test ./core -run TestKeysStay -update')
    print(f'core/content_{name}.go, look_{name}.go, art/act_{name}.py are there' if good else 'the data is not right yet, see above')
    return good


ART = '''"""The pictures of the act "NAME". acts.py says what may stand here."""
'''
LOOK = '''package main

// How the act "NAME" looks. Its rules lie in core/NAME.go.

func init() {
	actLook{}.join()
}
'''


def check(how=''):
    fast = how == 'fast'
    worn()
    good = together([
        ('format', 'test -z "$(gofmt -l . )" || (gofmt -l .; false)'),
        ('design', f'python3 docs/skills/validate.py && cp core/skills.json {LOGS}/skills.json && python3 art/skilldata.py docs/skills/skills.json && cmp core/skills.json {LOGS}/skills.json'),
        ('looks', 'python3 art/looks.py'),
        ('pixels', 'python3 art/pixels.py'),
        ('vet core', 'go vet ./core'),
        ('vet web', 'GOOS=js GOARCH=wasm go vet .'),
    ])
    if not good: return False
    run('compile', f'go test -c -o {LOGS}/core.test ./core')
    names = subprocess.run(f'{LOGS}/core.test -test.list .', shell=True, cwd=f'{ROOT}/core', text=True, capture_output=True).stdout.split()
    quick = [n for n in names if n not in SLOW + LONG]
    core = lambda part, some: (part, f'cd core && GOGC=800 {LOGS}/core.test -test.run "^({"|".join(some)})$"')
    jobs = [core(f'core tests {i + 1} of 3', quick[i::3]) for i in range(3)]
    if fast: jobs += [core('fair', ['TestActIsFair'])]
    jobs += [('interface tests', 'CGO_ENABLED=0 go test .')]
    if not fast: jobs += [core(n, [n]) for n in SLOW + (LONG if how == 'long' else []) if n in names] + [('web build', 'web/build.sh')]
    good = together(jobs)
    print('not done yet' if not good else 'all good' if how else 'all good, the two long simulations run with the release')
    return good


def fair(*args):
    tune, areas = 'tune' in args, [a for a in args if a != 'tune']
    p = subprocess.run(f'go test ./core -run "TestActIsFair|TestActChallenges" -v {"-in " + areas[0] if areas else ""} {"-tune" if tune else ""}', shell=True, cwd=ROOT, text=True, capture_output=True)
    if 'act_test.go' not in p.stdout: print((p.stdout + p.stderr)[:1500])
    for l in p.stdout.splitlines():
        if m := re.search(r'act_test.go:\d+: (.*)', l): print('  ' + m[1])
        elif m := re.match(r'\s*--- (PASS|FAIL): \w+/(\S+)', l): print(f'{m[1]} {m[2]}')
    return p.returncode == 0


def power(who, n, hp=None):
    d = design()
    for t in d['sets']:
        for e in t['enemies'] + [t['boss']]:
            if e['id'] == who:
                print(f'{who}: power {e["power"]} -> {n}' + (f', HP {e["hp"]} -> {hp}' if hp else ''))
                e['power'] = int(n)
                if hp: e['hp'] = int(hp)
                return save(d)
    sys.exit(f'{who} is not in the design. Guests and finales have their numbers in the content file of the act.')


def shots(act, part=''):
    if not run('web build with probe', 'PROBE=1 web/build.sh'): return False
    out = f'{LOGS}/shots'
    shutil.rmtree(out, ignore_errors=True)
    good = together([(f'shots {i + 1} of 4', f'node art/shots/shoot.js dist/web {out} art/shots/probe.js', dict(ACT=act, ONLY=part, SHARD=f'{i}/4')) for i in range(4)])
    from PIL import Image, ImageDraw
    files = sorted(glob.glob(out + '/*.png'))
    for old in glob.glob(f'{LOGS}/sheet-*.png'): os.remove(old)
    w, h, cols = 320, 240, 5
    for k in range(0, len(files), cols * 4):
        some = files[k:k + cols * 4]
        sheet = Image.new('RGB', (cols * w, -(-len(some) // cols) * (h + 14))); d = ImageDraw.Draw(sheet)
        for i, f in enumerate(some):
            x, y = i % cols * w, i // cols * (h + 14)
            sheet.paste(Image.open(f).convert('RGB').resize((w, h)), (x, y + 14)); d.text((x + 2, y + 1), os.path.basename(f)[:-4], fill='white')
        sheet.save(f'{LOGS}/sheet-{k // (cols * 4)}.png')
    print(f'{len(files)} pictures in {out}, look at the sheets: ' + ' '.join(sorted(glob.glob(f'{LOGS}/sheet-*.png'))))
    return good


def script(act):
    p = subprocess.run(['go', 'test', './core', '-run', 'TestScript', '-v', '-in', act], cwd=ROOT, text=True, capture_output=True)
    text = p.stdout.split('=== RUN   TestScript\n')[-1].split('--- PASS')[0].strip()
    print(text or p.stderr or 'there is no such act')
    return text


def plain(s): return re.sub(r'[^a-z0-9]+', ' ', s.lower().replace('’', "'").replace("'", '')).strip()


def words(folder, act):
    n = re.sub(r'\D', '', os.path.basename(folder.rstrip('/')))
    source = ' ' + plain(re.sub(r'<[^>]+>|\*', ' ', ''.join(open(f, encoding='utf-8').read() for f in glob.glob(f'{folder}/../../story/akt-{n}*.md') + glob.glob(f'{folder}/*.md')))) + ' '
    p = subprocess.run(['go', 'test', './core', '-run', 'TestScript', '-v', '-in', act], cwd=ROOT, text=True, capture_output=True).stdout
    if '## ' not in p: print(f'no act has the world or area {act}'); return False
    odd, where = 0, ''
    for l in p.splitlines():
        if l.startswith('## '): where = l[3:]; continue
        if not l.strip() or l[0] in '[-=' or l.startswith(('PASS', 'ok ')): continue
        said = l.removeprefix('> ').split(': ', 1)[-1]
        if plain(said) and f' {plain(said)} ' not in source: odd += 1; print(f'{where} | {l}')
    print(f'{odd} lines are not in the text file' if odd else 'every line is from the text file')
    return not odd


# What stories of language models have in common: the words of arXiv 2605.26492, then the props this game leans on.
WORN = dict(names=r'elias|mara|elara|elena|clara|lila|lyra|leo|kael|voss|vance|thorne|aris|finch|whiskers|eldoria', jobs=r'keepers?|bakers?|mayors?|clockmakers?|fisherm[ae]n|librarians?|conductors?',
            places=r'lighthouses?|clock ?towers?|bakery|librar(?:y|ies)|harbou?rs?|whispering woods', props=r'chairs?|stools?|lanterns?|soup|tea|knock(?:s|ed)?|envelopes?|jars?',
            waiting=r'(?:\w+ )?(?:years|decades)|all this time', hurt=r'lonely|ashamed|all alone|forgiven?|nobody (?:has |had )?(?:ever )?(?:asked|came|noticed)',
            words=r'delve[sd]?|tapestry|testament|vibrant|crucial|intricate|pivotal|realms?|profound|shimmer\w*|whisper\w*|hum(?:s|med|ming)?|echo(?:es|ed)?|ozone|somehow|unspoken', ours=r'nobody|always|quiet')
# Sentences that sound like one, shown whole: question 12. Many are fine, a human decides.
NOT = r"(?:\w+n't|'(?:s|re|m) not|(?:is|are|was|were|am) not)"
SOUNDS = {"it's not X, it's Y": rf"\b{NOT}\b[^.!?\"]{{1,60}}[.,;:!?] ?(?:just |only )?(?:it|that|this|he|she|they|we|i|you|those|these)(?:'s|'re|'m| is| are| was| were)\b(?! not)",
          'not just': r"\bnot (?:just|only|merely)\b|n't (?:just|only)\b",
          'no X, no Y': r"\bno \w+(?: \w+)?[.,] (?:and )?no \w+",
          'wise last line': r"[^.\"]*\b(?:sometimes|perhaps) (?:the|that|a|all|it|you)\b[^.\"]{5,90}\.|that's what \w+ (?:is|are) for|(?:not an? \w+, but|is what makes)",
          'body': r"\b(?:breath hitch|heart (?:pound|rac|hammer)|(?:barely|hardly) above a whisper|let that sink)\w*"}


def worn(*files):
    """Only warns: a word or a sentence may stay if this act needs it."""
    if files: lines = [l for f in files for l in open(f, encoding='utf-8')]
    else:
        diff = subprocess.run("git diff -U0 origin/dev -- 'core/content*.go'", shell=True, cwd=ROOT, text=True, capture_output=True).stdout
        lines = [l[1:] for l in diff.splitlines() if l.startswith('+') and not l.startswith('+++')]
    for kind, pattern in WORN.items():
        found = collections.Counter(m.lower() for l in lines for m in re.findall(rf'\b(?:{pattern})\b', l, re.I))
        if found: print(f'worn {kind}: ' + ', '.join(f'{w} {n}' for w, n in found.most_common(8)))
    for kind, pattern in SOUNDS.items():
        for l in lines:
            if re.search(pattern, l, re.I): print(f'sounds like {kind}: {l.strip()[:160]}')
    return True


def release(what, kind=''):
    after = lambda v: f'{v[0]}.{v[1]}.{v[2] + 1}' if kind == 'fix' else f'{v[0]}.{v[1] + 1}.0'
    sh = lambda c: subprocess.run(c, shell=True, cwd=ROOT, text=True, capture_output=True)
    if sh('git status --porcelain').stdout.strip(): sys.exit('commit first')
    sh('git fetch origin dev main --tags')
    def join():
        """Merges origin/dev. Two releases at once always collide in the version, which is raised below anyway."""
        if not sh('git merge --no-edit origin/dev').returncode: return True
        if sh('git diff --name-only --diff-filter=U').stdout.split() == ['core/VERSION']:
            sh('git checkout --theirs core/VERSION && git add core/VERSION && git commit --no-edit'); return True
        sh('git merge --abort'); return False
    if not join(): sys.exit('origin/dev does not merge by itself, look at the conflict')
    tags = [tuple(map(int, t[1:].split('.'))) for t in sh('git tag').stdout.split() if re.fullmatch(r'v\d+\.\d+\.\d+', t)]
    v = after(max(*tags, tuple(map(int, open(f'{ROOT}/core/VERSION').read().split('.')))))              # the tag of the last release may still be on its way
    open(f'{ROOT}/core/VERSION', 'w').write(v + '\n')
    if not check('fast' if kind == 'checked' else 'long'): sys.exit('nothing was published')
    trailer = sh('git log -1 --no-merges --format=%b').stdout
    trailer = '\n'.join(l for l in trailer.splitlines() if l.startswith(('Co-Authored-By', 'Claude-Session')))
    sh(f"git commit -qam '{what}, {v}' -m '{trailer}'")
    for _ in range(4):  # others push while the long check runs
        if not sh('git push origin HEAD:dev').returncode: break
        sh('git fetch origin dev main --tags')
        if not join(): sys.exit('origin/dev has moved and does not merge by itself. Solve it, check fast, and push: only what is new needs a look')
        now = open(f'{ROOT}/core/VERSION').read().strip()
        if f'v{v}' in sh('git tag').stdout or now != v:
            v = after(max(tuple(map(int, t.split('.'))) for t in (v, now)))
            open(f'{ROOT}/core/VERSION', 'w').write(v + '\n')
            sh(f"git commit -qam '{what}, {v}' -m '{trailer}'")
        print('origin/dev has moved, checking again')
        if not check('fast'): sys.exit('nothing was published')
    else: sys.exit('origin/dev moves faster than the check')
    for c in (f'rm -rf {LOGS}/main && git worktree prune && git worktree add -q --detach {LOGS}/main origin/main',
              f"cd {LOGS}/main && git merge --no-ff -q -m 'Release {v}' -m '{trailer}' {sh('git rev-parse HEAD').stdout.strip() and 'origin/dev'} && git push origin HEAD:main"):
        p = sh(c)
        if p.returncode: sys.exit(f'{c}\n{p.stdout}{p.stderr}')
    sh(f'git worktree remove --force {LOGS}/main')
    for _ in range(80):
        time.sleep(15)
        if f'v{v}' in sh('git ls-remote --tags origin').stdout: print(f'{v} is live'); return True
    print(f'{v} is on main, but the tag did not come within twenty minutes: look at the Actions'); return False


def art(branch, *places):
    """The branch of the artist holds acts that nobody builds yet. Their scripts may come along, their pictures would only make the game larger."""
    sh = lambda c: subprocess.run(c, shell=True, cwd=ROOT, text=True, capture_output=True)
    if sh('git status --porcelain').stdout.strip(): sys.exit('commit first')
    branch = 'origin/' + branch.removeprefix('origin/')
    sh(f'git fetch origin {branch.removeprefix("origin/")}')
    sh(f'git merge --no-commit --no-ff {branch}')
    ours = lambda f: re.fullmatch(rf'assets/({"|".join(places) or "-"})_\w+\.png|stands_({"|".join(places) or "-"})\.go', f)
    for f in sh('git diff --cached --name-only --diff-filter=A HEAD').stdout.split():
        if f.startswith(('assets/', 'stands_')) and not ours(f): sh(f'git rm -q -f --cached {f}'); os.remove(f'{ROOT}/{f}')
    for f in sh(f'git ls-tree -r --name-only {branch}').stdout.split():
        if ours(f): sh(f'git checkout {branch} -- {f}')
    if left := sh('git diff --name-only --diff-filter=U').stdout.split(): print('solve these by hand, then commit: ' + ' '.join(left)); return False
    if sh('git status --porcelain').stdout.strip() or os.path.exists(f'{ROOT}/.git/MERGE_HEAD'): sh("git commit -q -m 'Merge the scripts of the artist'")
    print('merged, now with ' + (', '.join(places) or 'no places')); return True


def brief(folder, part):
    order = open(f'{ROOT}/docs/akte/{part}.md', encoding='utf-8').read()
    n = re.sub(r'\D', '', os.path.basename(folder.rstrip('/')))
    rules = open(f'{ROOT}/.claude/agents/act-builder.md', encoding='utf-8').read().split('---\n')[-1].strip()
    print(rules + '\n')
    print(order.replace('<ORDNER>', folder.rstrip('/')).replace('<NR>', n))
    return True


if __name__ == '__main__':
    commands = dict(new=new, brief=brief, check=check, fair=fair, power=power, shots=shots, script=script, words=words, worn=worn, release=release, art=art)
    if len(sys.argv) < 2 or sys.argv[1] not in commands: sys.exit(__doc__)
    sys.exit(not commands[sys.argv[1]](*sys.argv[2:]))
