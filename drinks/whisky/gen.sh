#!/bin/bash
# print JSON for the next N frames and mark them pending
cd "$(dirname "$0")"; N=${1:-8}
python3 next.py $N > /tmp/claude-0/-home-user-lookme-viewer/e6a327de-202d-5d69-ad39-e0c29b61606a/scratchpad/whi_next.json
python3 -c "
import json;d=json.load(open('/tmp/claude-0/-home-user-lookme-viewer/e6a327de-202d-5d69-ad39-e0c29b61606a/scratchpad/whi_next.json'))
open('frames/pending.txt','a').write(''.join(f'{r[\"index\"]} x\n' for r in d)); print(json.dumps(d))"
