#!/usr/bin/env python3
# Provenance: copied verbatim (logic unchanged) on 2026-12-20 from
# the authoring machine /home/the authoring records/
# by the Class-2 skill programme ( fold into fleet-census-reconcile).
# One-shot audit script  for the 2026-12-19 DISTANCE/tracker
# reconciliation — see references/sweep-scripts.md before re-running.
"""Systematic variant-cluster sweep over DISTANCE.tsv (877 keys).

Generation: (a) iterative suffix stripping (raw + slug-normalised stems),
(b) token-prefix with suffix-class remainder, (c) token-set Jaccard >= 0.5.
Only pairs NOT already in one named-pair component (clusters.json) are candidates.
Adjudication is encoded explicitly below (ACCEPT / FLAG lists, specific REJECT
reasons); every other candidate is rejected by the reason classifier.
Outputs sweep-results.json next to this script. Analysis only.
"""
import csv, json, re, itertools, os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = '/home/the authoring records/'
CJ = '/home/the authoring records/'

dist = {}
with open(DIST) as f:
    for r in csv.DictReader(f, delimiter='\t'):
        dist[r['title_key']] = r['extraction_state']
named = json.load(open(CJ))['clusters']

# ---------- suffix classes (reconciliation section 3 + task spec) ----------
ARCH = {'zip', 'rar', '7z'}
PLAT = {'pc', 'win', 'win32', 'win64', 'windows', 'linux', 'mac', 'android', 'steam',
        'x86', 'x64', '64', '32', '64bit', '32bit'}
LANG = {'en', 'eng', 'english'}
ED = {'uncen', 'uncensored', 'full', 'public', 'comp', 'files'}
UMBRELLA = {'hypno', 'hypnosis', 'kimochi', 'otomi-games', 'luna', 'aura'}

def is_version(tok):
    return bool(re.fullmatch(r'\d+', tok) or re.fullmatch(r'v\d+([.]\d+)*[a-z]?', tok)
                or re.fullmatch(r'ver\d+.*', tok) or re.fullmatch(r'\d+[.]\d+.*', tok)
                or re.fullmatch(r'r\d+', tok) or re.fullmatch(r'\d+[a-z]', tok))

def is_suffix(tok):
    return tok in ARCH or tok in PLAT or tok in LANG or tok in ED or is_version(tok)

def strip_stem(key):
    t = key.split('-')
    while len(t) > 1:
        if len(t) >= 2 and t[-2] == 'asset' and t[-1].isdigit():
            t = t[:-2]; continue
        if is_suffix(t[-1]):
            t = t[:-1]; continue
        break
    return '-'.join(t)

# ---------- component machinery ----------
class DSU:
    def __init__(self, items): self.p = {x: x for x in items}
    def find(self, x):
        while self.p[x] != x: self.p[x] = self.p[self.p[x]]; x = self.p[x]
        return x
    def union(self, a, b): self.p[self.find(a)] = self.find(b)
    def comps(self):
        d = defaultdict(list)
        for x in self.p: d[self.find(x)].append(x)
        return [sorted(v) for v in d.values() if len(v) > 1]

def named_dsu():
    d = DSU(dist.keys())
    for ks in named.values():
        for k in ks[1:]: d.union(ks[0], k)
    return d

base = named_dsu()
def same_named(a, b): return base.find(a) == base.find(b)

# ---------- candidate generation ----------
keys = sorted(dist)
cand = {}  # (a,b) -> evidence string
def add(a, b, ev):
    if a == b or same_named(a, b): return
    k = (a, b) if a < b else (b, a)
    cand.setdefault(k, ev)

g = defaultdict(list)
for k in keys: g[strip_stem(k)].append(k)
for stem, ks in g.items():
    for a, b in itertools.combinations(sorted(set(ks)), 2):
        add(a, b, f'(a) suffix-strip stem={stem}')
g2 = defaultdict(list)
for k in keys: g2[strip_stem(k).replace('-', '')].append(k)
for stem, ks in g2.items():
    for a, b in itertools.combinations(sorted(set(ks)), 2):
        add(a, b, f'(a) suffix-strip slug-normalised stem={stem}')
sg = defaultdict(list)
for k in keys: sg[k.replace('-', '').replace('.', '')].append(k)
for s, ks in sg.items():
    for a, b in itertools.combinations(sorted(set(ks)), 2):
        add(a, b, f'(slug) hyphen/dot-normalised equality {s}')
ag = defaultdict(list)
for k in keys: ag[k[4:] if k.startswith('the-') else k].append(k)
for s, ks in ag.items():
    for a, b in itertools.combinations(sorted(set(ks)), 2):
        add(a, b, f'(slug) leading-article normalised {s}')
tok = {k: k.split('-') for k in keys}
for a, b in itertools.combinations(keys, 2):
    if same_named(a, b): continue
    ta, tb = tok[a], tok[b]
    for short, lng, ka, kb in ((ta, tb, a, b), (tb, ta, b, a)):
        if len(short) < len(lng) and lng[:len(short)] == short:
            rem = lng[len(short):]
            if rem and all(is_suffix(x) for x in rem):
                add(ka, kb, f'(b) token-prefix, suffix-class remainder {rem}')
tokset = {k: set(v) for k, v in tok.items()}
for a, b in itertools.combinations(keys, 2):
    if same_named(a, b): continue
    sa, sb = tokset[a], tokset[b]
    j = len(sa & sb) / len(sa | sb)
    if j >= 0.5: add(a, b, f'(c) token-set Jaccard {j:.2f}')

# ---------- adjudication (conservative; explicit) ----------
ACCEPT = {  # pair -> evidence class
 ('back-alley-tales', 'backalley-tales'): 'slugification (hyphenation)',
 ('changr', 'changr-0-04-4-pc'): 'version + platform suffix',
 ('commanding-a-harem', 'commandingaharem-1-1-11-7p-linux'): 'slugification + version + platform suffix',
 ('corrupted-kingdoms', 'corruptedkingdoms-0-2-2-pc'): 'slugification + version + platform suffix',
 ('cyborg-v3', 'cyborg-v4'): 'version suffix (cf. named astreia version pair)',
 ('demons-servant', 'demons-servant-v0-38'): 'version suffix',
 ('fallen-soldier', 'fallensoldier'): 'slugification (hyphenation)',
 ('hypnotic-eyes', 'hypnotic-eyes-v1-0'): 'version suffix',
 ('mia-milk-ranch', 'miamilkranch'): 'slugification (hyphenation)',
 ('milk-milfs-icecream-1-2-pc', 'milkmilfsicecream-1-2-pc'): 'slugification (hyphenation)',
 ('monster-girl-jungle', 'monster-girl-jungle-0-4-steam'): 'version + platform suffix',
 ('newlivesnewpleasures', 'newlivesnewpleasures-0-0-4-pc'): 'version + platform suffix',
 ('noods-mac', 'noods-windows'): 'platform suffix (two platform keyings of one stem)',
 ('outdoor-expose-girl-rena', 'outdoorexposegirlrena'): 'slugification (hyphenation)',
 ('snapshot', 'snapshot-v099652'): 'version suffix',
 ('snapshot-android-v099652', 'snapshot-v099652'): 'platform suffix',
 ('snapshot-v099652', 'snapshot-v09966'): 'version suffix',
 ('tangled-by-tentacles-2-2', 'tangledbytentacles-2-2'): 'slugification (hyphenation)',
 ('elise-and-the-spellbinding-marionette', 'elise-and-the-spellbinding-marionette-v1-0'): 'version suffix [extends named cluster]',
 ('hypnosis2-v1-017', 'hypnosis2-v1017'): 'slugification (dotted vs dashed version) [extends named cluster]',
 ('hypnosis-card-v1-02', 'hypnosis-card-v102'): 'slugification (dotted vs dashed version) [extends named cluster]',
 ('mimic-in-the-dungeon-0-3-2-win', 'mimicinthedungeon-0-3-2-win'): 'slugification (hyphenation) [extends named cluster]',
 ('soldgirl-town', 'soldgirltown'): 'slugification (hyphenation) [extends named cluster]',
 ('special-harem-class-0-4-5a-pc', 'specialharemclass-0-4-5a-pc'): 'slugification (hyphenation) [extends named cluster]',
}
FLAG = {  # pair -> (flag class, note)
 ('an-angle-animated', 'an-angle-animated-asset-2'): ('format-copy-sibling', 'section 9.1 lists base and -asset-2 as separate exact matches, no variant note'),
 ('an-angle-animated', 'an-angle-animated-gltf'): ('format-copy-sibling', 'section 9.1 lists base and -gltf as separate exact matches, no variant note'),
 ('bodysuit-lingerie-fbx', 'bodysuit-lingerie-fbx-asset-2'): ('format-copy-sibling', '-asset-2 sibling, cf. section 9.1 treatment'),
 ('cybergirl', 'cybergirl-asset-2'): ('format-copy-sibling', '-asset-2 sibling, cf. section 9.1 treatment'),
 ('cybergirl', 'cybergirl-gltf'): ('format-copy-sibling', '-gltf sibling, cf. section 9.1 treatment'),
 ('female-body-base', 'female-body-base-asset-2'): ('format-copy-sibling', '-asset-2 sibling, cf. section 9.1 treatment'),
 ('godette-rigged', 'godette-rigged-asset-2'): ('format-copy-sibling', '-asset-2 sibling, cf. section 9.1 treatment'),
 ('hellen-high-heel-platform-boots', 'hellen-high-heel-platform-boots-asset-2'): ('format-copy-sibling', '-asset-2 sibling, cf. section 9.1 treatment'),
 ('luna', 'luna-asset-2'): ('format-copy-sibling', '-asset-2 sibling; base stem luna is a named umbrella stem, extra caution'),
 ('texturetest', 'texturetest-asset-2'): ('format-copy-sibling', '-asset-2 sibling, cf. section 9.1 treatment'),
 ('hypnosis-card-2', 'hypnosis-card-v1-02'): ('numeric-tail-copy', "trailing '-2' may be a copy/version tail; not provably the v1.02 keying [flagged extension of accepted cluster]"),
 ('free-download-female-anime', 'free-download-female-anime-1'): ('numeric-tail-copy', "trailing '-1' numeric tail; copy vs part not provable from the slug"),
 ('lioras-price-of-dignity-linux-0-9-0-public', 'lioras-price-of-dignity-linux-0-9-0-public-1'): ('numeric-tail-copy', "trailing '-1' after a full version+edition keying; copy tail, not a version step"),
 ('secretmind', 'windows-secretmind'): ('platform-prefix', "platform marker in prefix position ('windows-...'), outside the letter of section 3's suffix classes; reconciliation kept the two keyings in separate pairings"),
 ('doujin-fever', 'doujin-fever-night-assault'): ('title-continuation-ambiguous', 'shorter key is a complete plausible title and the longer adds a subtitle; truncation vs distinct subtitled release not provable from slugs'),
}
REJECT_SPECIFIC = {
 ('hypnosis-app', 'hypnosis-app-2'): "numbered sequel: 'hypnosis-app' (App 1 line) vs 'Hypnosis App 2' are distinct works; '-2' is a title numeral, not a version suffix",
 ('hypnosis-app', 'hypnosis-app-2-en'): "numbered sequel (App 2, -en keying) vs App 1 stem; distinct works",
 ('hypnosis-app', 'hypnosis-app-uncensored'): "distinct edition work: '-uncensored' keying is the App 1 Uncensored release, a separately tracked work, not a keying variant of the plain stem row",
 ('hypnosis-app-2', 'hypnosis-app-uncensored'): 'App 2 vs App 1 Uncensored: distinct works sharing a series stem',
 ('hypnosis-app-2-en', 'hypnosis-app-uncensored'): 'App 2 (-en) vs App 1 Uncensored: distinct works sharing a series stem',
 ('audioelk-lewd-library-sex-schlop-vol-1', 'audioelk-lewd-library-sex-schlop-vol-2'): 'numbered volumes (parts) of a series, not versions of one work',
 ('hades', 'hades-ii'): 'roman-numeral sequel, distinct work',
 ('aim-for-goblin-master', 'goblin-master'): 'distinct titles sharing generic words; relation is a leading-word difference, not a named suffix class',
 ('dojo-ntr', 'kendo-dojo-secret-ntr'): 'distinct titles sharing generic words (dojo/ntr)',
 ('business-girl-texture', 'business-girl-unreal'): 'distinct asset products sharing a generic stem; differing token is a subject/engine word, not a suffix class',
 ('a-room-in-a-dungeon', 'find-a-wife-in-a-dungeon'): 'distinct titles sharing generic words',
 ('banisher-of-lust', 'lust-of-rome'): 'distinct titles sharing a generic word',
}
def norm_pair(a, b): return (a, b) if a < b else (b, a)
ACCEPT = {norm_pair(*k): v for k, v in ACCEPT.items()}
FLAG = {norm_pair(*k): v for k, v in FLAG.items()}
REJECT_SPECIFIC = {norm_pair(*k): v for k, v in REJECT_SPECIFIC.items()}

def reject_reason(a, b):
    if norm_pair(a, b) in REJECT_SPECIFIC: return REJECT_SPECIFIC[norm_pair(a, b)]
    ta, tb = tokset[a], tokset[b]
    ma = re.match(r'^(rj\d+)', a); mb = re.match(r'^(rj\d+)', b)
    if ma and mb and ma.group(1) != mb.group(1):
        return 'distinct RJ codes = distinct works; only a suffix class is shared'
    if a.startswith('otomi-games') and b.startswith('otomi-games'):
        return 'umbrella family (otomi-games): distinct per-archive hash tokens are distinct works (section 3)'
    if strip_stem(a) in UMBRELLA or strip_stem(b) in UMBRELLA or a in UMBRELLA or b in UMBRELLA:
        return 'umbrella stem relation (section 3): prefix through a generic stem is not a variant pair'
    diff = ta ^ tb
    if diff and all(is_suffix(x) or x in ('asset', 'gltf', 'fbx') for x in diff):
        return 'shared version/platform/format tokens only; title stems differ'
    if ta <= tb or tb <= ta:
        return 'token-prefix relation but remainder is title words (subtitle/continuation), not a named suffix class; distinct-work risk, conservative reject'
    return 'token overlap only (Jaccard); no named-class variant relation'

verdicts = []
for (a, b), ev in sorted(cand.items()):
    if (a, b) in ACCEPT: verdicts.append({'pair': [a, b], 'states': [dist[a], dist[b]], 'generation': ev, 'verdict': 'accept', 'evidence_class': ACCEPT[(a, b)]})
    elif (a, b) in FLAG: verdicts.append({'pair': [a, b], 'states': [dist[a], dist[b]], 'generation': ev, 'verdict': 'flag', 'evidence_class': FLAG[(a, b)][0], 'note': FLAG[(a, b)][1]})
    else: verdicts.append({'pair': [a, b], 'states': [dist[a], dist[b]], 'generation': ev, 'verdict': 'reject', 'reason': reject_reason(a, b)})
missing = [p for p in list(ACCEPT) + list(FLAG) if p not in cand]
assert not missing, f'adjudicated pairs not generated as candidates: {missing}'

# ---------- combined census ----------
def census(extra_pairs):
    d = named_dsu()
    for a, b in extra_pairs: d.union(a, b)
    comps = d.comps()
    dis = [c for c in comps if len({dist[k] for k in c}) > 1]
    return {'clusters': len(comps), 'keys_covered': sum(len(c) for c in comps),
            'disagreeing_clusters': len(dis), 'disagreeing_keys': sum(len(c) for c in dis),
            'components': comps, 'disagreeing_components': dis}

acc_pairs = [tuple(v['pair']) for v in verdicts if v['verdict'] == 'accept']
flag_pairs = [tuple(v['pair']) for v in verdicts if v['verdict'] == 'flag']
c_named = census([]); c_acc = census(acc_pairs); c_all = census(acc_pairs + flag_pairs)

def new_components(c_from, c_to):
    from_sets = {frozenset(c) for c in c_from['components']}
    return [c for c in c_to['components'] if frozenset(c) not in from_sets]

out = {
 'universe': {'keys': len(dist), 'source': 'DISTANCE.tsv (corrected register)'},
 'named_only': {k: c_named[k] for k in ('clusters', 'keys_covered', 'disagreeing_clusters', 'disagreeing_keys')},
 'named_plus_accepted': {k: c_acc[k] for k in ('clusters', 'keys_covered', 'disagreeing_clusters', 'disagreeing_keys')},
 'named_plus_accepted_plus_flagged': {k: c_all[k] for k in ('clusters', 'keys_covered', 'disagreeing_clusters', 'disagreeing_keys')},
 'lost_document_claim': {'keys_in_variant_clusters': 279, 'disagreeing_clusters': 58},
 'candidates_generated': len(cand),
 'verdict_counts': {v: sum(1 for x in verdicts if x['verdict'] == v) for v in ('accept', 'flag', 'reject')},
 'new_or_extended_components_accepted': [
   {'members': [{'key': k, 'state': dist[k]} for k in c],
    'disagreeing': len({dist[k] for k in c}) > 1,
    'kind': 'extension-of-named' if any(not same_named(c[0], k) and False for k in []) else ('new' if all(len([x for x in c_named['components'] if k in x]) == 0 for k in c) else 'extension-of-named')}
   for c in new_components(c_named, c_acc)],
 'new_or_extended_components_flagged_only': [
   {'members': [{'key': k, 'state': dist[k]} for k in c],
    'disagreeing': len({dist[k] for k in c}) > 1}
   for c in new_components(c_acc, c_all)],
 'accepted_edges': [v for v in verdicts if v['verdict'] == 'accept'],
 'flagged_edges': [v for v in verdicts if v['verdict'] == 'flag'],
 'rejected_candidates': [v for v in verdicts if v['verdict'] == 'reject'],
 'orphan_flag_note': "sasha-asset-2 (none) is a format-copy sibling with no base key in the register; it forms no cluster in any census.",
}
json.dump(out, open(os.path.join(HERE, 'sweep-results.json'), 'w'), indent=1)
for name, c in (('named', c_named), ('named+accepted', c_acc), ('named+accepted+flagged', c_all)):
    print(f"{name}: {c['clusters']} clusters, {c['keys_covered']} keys, {c['disagreeing_clusters']} disagreeing")
print('candidates:', len(cand), out['verdict_counts'])
print('new/extended (accepted):')
for c in out['new_or_extended_components_accepted']: print(' ', c['kind'], [f"{m['key']}={m['state']}" for m in c['members']], 'DISAGREE' if c['disagreeing'] else '')
print('new/extended (flagged only):')
for c in out['new_or_extended_components_flagged_only']: print(' ', [f"{m['key']}={m['state']}" for m in c['members']], 'DISAGREE' if c['disagreeing'] else '')
