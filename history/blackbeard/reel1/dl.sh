#!/bin/bash
# download vertical frames listed in vframes/urls.txt, flatten transparency onto white, jpg copies
cd "$(dirname "$0")/vframes"; B=https://d8j0ntlcm91z4.cloudfront.net/user_35NOdNk1NKtyC7RbzyCbNu39KlI
grep -v '^#' urls.txt | while read n s; do grep -qx "$n $s" .got 2>/dev/null && continue
  curl -sf -o v$n.png "$B/hf_$s.png" && python3 -c "from PIL import Image; im=Image.open('v$n.png').convert('RGBA'); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im); bg=bg.convert('RGB'); bg.save('v$n.png'); bg.save('v$n.jpg',quality=92)" && echo "$n $s" >> .got
done
