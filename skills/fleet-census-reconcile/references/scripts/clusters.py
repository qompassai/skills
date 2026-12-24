# Provenance: copied verbatim (logic unchanged) on 2026-12-20 from
# the authoring machine /home/the authoring records/
# by the Class-2 skill programme ( fold into fleet-census-reconcile).
# One-shot audit script  for the 2026-12-19 DISTANCE/tracker
# reconciliation — see references/sweep-scripts.md before re-running.
import re, csv, json
from collections import defaultdict

REC = open('/home/the authoring records/').read().splitlines()
def section(lines, startpat, endpat=None):
    out, on = [], False
    for ln in lines:
        if re.match(startpat, ln): on = True; continue
        if on and endpat and re.match(endpat, ln): break
        if on: out.append(ln)
    return out
def parse_table(lines):
    rows = []
    for ln in lines:
        if not ln.startswith('|') or '---' in ln[:6]: continue
        rows.append([c.strip() for c in ln.split('|')[1:-1]])
    return rows

dist = {}
with open('/home/the authoring records/') as f:
    for row in csv.DictReader(f, delimiter='\t'):
        dist[row['title_key']] = row['extraction_state']

parent = {k: k for k in dist}
def find(x):
    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b, why, log):
    if a not in dist or b not in dist:
        log.append(f'EDGE-MISS {why}: {a!r} / {b!r}'); return
    ra, rb = find(a), find(b)
    if ra != rb: parent[ra] = rb

log = []
# edges from 9.2
s92 = [r for r in parse_table(section(REC, r'^### 9\.2 ', r'^### 9\.3 ')) if len(r) >= 7 and r[0] != 'DISTANCE key']
for r in s92: union(r[0], r[2], '9.2', log)
# edges from 9.1 class A notes
s91 = [r for r in parse_table(section(REC, r'^### 9\.1 ', r'^### 9\.2 ')) if len(r) >= 6 and r[0] != 'DISTANCE key (= tracker slug)']
for r in s91:
    if r[4] == 'A':
        m = re.search(r"variant key\(s\) \[([^\]]*)\]", r[5])
        if m:
            for v in re.findall(r"'([^']+)'", m.group(1)):
                union(r[0], v, '9.1A-note', log)
# edges from 9.3 within-register variants (targets read from the notes verbatim)
s93 = [r for r in parse_table(section(REC, r'^### 9\.3 ', r'^### 9\.4 ')) if len(r) >= 4 and r[0] != 'DISTANCE key']
manual = {
 'drowsy-chat-demo': 'drowsy-chat',
 'erotas-princess-knight-rucimia': 'erotas-princess-knight-rucimiver12-uncen',
 'erotas-princess-knight-rucimia-en': 'erotas-princess-knight-rucimiver12-uncen',
 'hypnogen': 'hypnogen-v0-1-2',
 'modification-app-en': 'modification-app-0-12-3-win-64',
 'p5-a-0.1-pc': 'p5-a-0-1-pc',
 'projekt-melody-en': 'projekt-melody-a-nut-between-worlds-alpha-0-6-1-5-uncensored-full-zip',
 'rj01256520-android-files': 'rj01256520-android',
}
for r in s93:
    if r[2] == 'WITHIN-REGISTER VARIANT':
        union(r[0], manual[r[0]], '9.3', log)

clusters = defaultdict(list)
for k in dist: clusters[find(k)].append(k)
multi = {root: sorted(ks) for root, ks in clusters.items() if len(ks) > 1}
covered = sum(len(ks) for ks in multi.values())
disagree = {root: ks for root, ks in multi.items() if len({dist[k] for k in ks}) > 1}
print(f'named-pair reconstruction: {len(multi)} clusters, {covered} DISTANCE keys covered')
print(f'of those, state-disagreeing clusters: {len(disagree)} (keys in them: {sum(len(v) for v in disagree.values())})')
print(f'agreeing clusters: {len(multi) - len(disagree)}')
print('edge misses:', log)
print()
print('DISAGREEING clusters (canonical-candidate = tracker-slug key listed first where identifiable):')
for root, ks in sorted(disagree.items()):
    print(' *', ' | '.join(f'{k}={dist[k]}' for k in ks))
json.dump({'clusters': {r: ks for r, ks in multi.items()},
           'disagreeing': {r: ks for r, ks in disagree.items()}},
          open('/home/the authoring records/', 'w'), indent=1)
