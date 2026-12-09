"""Documentation-only cost and preservation regression checks. No application code."""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
text = (ROOT / '100_master_prd.md').read_text(encoding='utf-8')
baseline = json.loads((ROOT / 'preservation-baseline.json').read_text(encoding='utf-8'))
original = json.loads((ROOT / 'original-reference-manifest.json').read_text(encoding='utf-8'))
archived = (ROOT / '100_master_prd.v3.3.0.baseline.md').read_bytes()
urls = set(re.findall(r'https?://[^\s<>|)]+', text))
ids = set(re.findall(r'\b(?:F-[A-Z0-9]+-\d{3}|(?:US|IF|FL|CP|WP|R|A|D|Q|REF|NFR|KPI|G|SCR)-\d{3})\b', text))
checks = []
checks.append(('baseline unchanged', hashlib.sha256(archived).hexdigest() == baseline['sha256']))
checks.append(('all prior IDs preserved', set(baseline['ids']) <= ids))
checks.append(('all prior URLs preserved', set(baseline['urls']) <= urls))
checks.append(('all original dependency URLs preserved', set(original['urls']) <= urls))
checks.append(('cost revision version', 'Version: 3.4.0' in text))
for phrase in ['### 8.8 Cost model and spending controls', '### 11.8 Storage alternatives and selection',
               '### 12.5 Storage implementation and migration contract', '### 24.3 Original detail preservation ledger',
               '### 24.4 Original URL preservation ledger', 'BudgetPolicy', 'BudgetReservation',
               'project-wide', 'bulkDocs', 'GitHub Pages commercial-use restriction',
               'F-OPS-017', 'US-041', 'CP-013', 'IF-023']:
    checks.append((phrase, phrase in text))
# Existing feature IDs and descriptions remain byte-for-byte; new detail is additive.
old_text = (ROOT / '100_master_prd.v3.3.0.baseline.md').read_text(encoding='utf-8')
old_features = [line for line in old_text.splitlines() if re.match(r'^\| F-[A-Z0-9]+-\d{3} \|', line)]
checks.append(('all 160 previous feature rows unchanged', all(line in text for line in old_features)))
checks.append(('24 numbered sections', re.findall(r'^## (\d+)\.', text, re.M) == [str(i) for i in range(1,25)]))
missing_original = sorted(set(original['urls']) - urls)
missing_old = sorted(set(baseline['urls']) - urls)
for name, passed in checks:
    print(('PASS ' if passed else 'FAIL ') + name)
if missing_original:
    print('Missing original URLs: ' + json.dumps(missing_original))
if missing_old:
    print('Missing prior URLs: ' + json.dumps(missing_old))
result = {'passed':sum(ok for _,ok in checks),'failed':sum(not ok for _,ok in checks),
          'baseline_urls':len(baseline['urls']),'original_urls':len(original['urls']),
          'current_urls':len(urls),'prior_ids':len(baseline['ids']),
          'features':len(re.findall(r'^\| F-[A-Z0-9]+-\d{3} \|', text, re.M)),
          'stories':len(re.findall(r'^- \*\*ID\*\*: US-\d{3}', text, re.M))}
print(json.dumps(result))
sys.exit(1 if result['failed'] else 0)
