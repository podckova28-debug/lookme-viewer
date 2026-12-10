#!/bin/bash
# download frames listed in frames/urls.txt (n stamp_jobid) -> PNG in scratchpad ($PNG), jpg copies in frames/jpg for review/git
cd "$(dirname "$0")/frames"; mkdir -p jpg; PNG=${PNG:-/tmp/claude-0/s/674697335403/scratchpad/png}; mkdir -p $PNG
B=https://d8j0ntlcm91z4.cloudfront.net/user_35NOdNk1NKtyC7RbzyCbNu39KlI
grep -v '^#' urls.txt | while read n s; do f=$(printf "f%03d" $n)
  if ! grep -qx "$n $s" .got 2>/dev/null; then curl -sf -o $PNG/$f.png "$B/hf_$s.png" && echo "$n $s" >> .got
    python3 -c "from PIL import Image; im=Image.open('$PNG/$f.png').convert('RGBA'); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im); bg=bg.convert('RGB'); bg.save('$PNG/$f.png'); bg.save('jpg/$f.jpg',quality=90)"; fi
done
# white-out areas listed in frames/patches.txt (n x0 y0 x1 y1, full-size pixels) — free local fixes, idempotent
grep -v '^#' patches.txt 2>/dev/null | while read n x0 y0 x1 y1; do f=$(printf "f%03d" $n)
  python3 -c "from PIL import Image,ImageDraw; im=Image.open('$PNG/$f.png').convert('RGB'); ImageDraw.Draw(im).rectangle(($x0,$y0,$x1,$y1),fill='white'); im.save('$PNG/$f.png'); im.save('jpg/$f.jpg',quality=90)"; done
