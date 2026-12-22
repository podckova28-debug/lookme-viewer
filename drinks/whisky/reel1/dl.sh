#!/bin/bash
# download vertical frames listed in vframes/urls.txt (later lines win), make jpg copies
cd "$(dirname "$0")/vframes"; B=https://d8j0ntlcm91z4.cloudfront.net/user_35NOdNk1NKtyC7RbzyCbNu39KlI
for n in $(awk '{print $1}' urls.txt | sort -un); do s=$(awk -v n=$n '$1==n{s=$2} END{print s}' urls.txt)
  if ! grep -qx "$s" .got 2>/dev/null; then curl -s -o v$n.png "$B/hf_$s.png" && echo "$s" >> .got
    python3 -c "from PIL import Image; Image.open('v$n.png').convert('RGB').save('v$n.jpg',quality=90)"; fi; done
