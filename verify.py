"""Check snapshot integrity. With --online, also re-fetch GitHub evidence."""
import argparse
import base64
import hashlib
import json
import urllib.request
from pathlib import Path
from datetime import datetime

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--online', action='store_true')
args = parser.parse_args()
head = '20df56514ddfece41847a827cc3bfc15aedffc86'
other = '46901c328b59c6b9a35af777ed603137c5d5496d'
blob = 'd6356c484e94b3709de42fd89c82ed589e581ef9'
digest = 'fc0668f5cb3a0878b2eb9551e7d82d254f3662d014ffb45f6692c676dfd668d4'
path = 'proofs/Erdos509.erdos_509.lean'
repo = 'https://api.github.com/repos/lefttosolve2/open-math-agents/'

def require(ok, message):
    if not ok:
        raise SystemExit('Check failed: ' + message)

def read(name):
    return json.loads((root / 'evidence' / (name + '.json')).read_bytes())

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent':'Erdos509-record-verification'})
    with urllib.request.urlopen(req, timeout=45) as response:
        return response.read()

for file in (root / 'SHA256SUMS', root / 'original' / 'SHA256SUMS'):
    for line in file.read_text().splitlines():
        sha, item = line.split('  ', 1)
        require(hashlib.sha256((file.parent / item).read_bytes()).hexdigest() == sha, item)

data = (root / 'original' / path).read_bytes()
require(len(data) == 253676 and hashlib.sha256(data).hexdigest() == digest, 'proof SHA-256')
require(hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest() == blob, 'Git blob')
pr, files, run, gao = map(read, ['github-pr','github-files','github-run','comparison'])
require(pr['by'] == 'ksepehr' and pr['head'] == head and pr['created_at'] == '2026-12-15T16:28:49Z', 'PR')
require(len(files) == 1 and files[0]['sha'] == blob and files[0]['filename'] == path, 'file list')
require(run['created_at'] == '2026-12-15T16:38:14Z' and run['name'] == 'check-proof #298833'
        and run['head_sha'] == head and run['id'] == 49591792993, 'workflow')
require(gao['sha'] == other and gao['committer_date'] == '2026-12-16T14:52:01Z', 'comparison')
def timeof(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00'))
print('Packet hashes, source identity, and recorded identifiers match.')
print('Difference between the recorded GitHub run and comparison commit:', timeof(gao['committer_date']) - timeof(run['created_at']))
if args.online:
    live = json.loads(fetch(repo + 'actions/runs/49591792993'))
    require(all(live[k] == run[k] for k in ('head_sha','id','created_at','name','event')), 'live workflow')
    require(live['head_repository']['full_name'] == 'ksepehr/open-math-agents', 'source repository')
    item = json.loads(fetch(repo + 'pulls/298833'))
    require(item['created_at'] == pr['created_at'] and item['user']['login'] == pr['by'], 'live PR')
    if item['head']['sha'] != head:
        print('The PR head has changed since this record. Checking the historical commit.')
    src = json.loads(fetch('https://api.github.com/repos/ksepehr/open-math-agents/contents/' + path + '?ref=' + head))
    require(src['sha'] == blob and base64.b64decode(src['content']) == data, 'live source')
    record = json.loads(fetch('https://api.github.com/repos/Leo66Gao/solved-conjectures/commits/' + other))
    require(record['sha'] == other and record['commit']['committer']['date'] == gao['committer_date'], 'comparison date')
    print('GitHub run, opening time, proof bytes and comparison commit checked online.')
print('Run Lean separately to check the theorem. See README.md.')
