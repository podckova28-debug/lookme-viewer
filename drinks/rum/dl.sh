#!/bin/bash
# download frames listed in frames/urls.txt that are missing (or listed newer), make jpg copies.
# Older rum entries store only HHMMSS_jobid; the date (2026-11-21 etc.) is tried as a prefix.
cd "$(dirname "$0")/frames"; mkdir -p jpg
B=https://d8j0ntlcm91z4.cloudfront.net/user_35NOdNk1NKtyC7RbzyCbNu39KlI
grep -v '^#' urls.txt | while read n s; do f=$(printf "f%02d.png" $((10#$n)))
  if [ ! -f "$f" ] || ! grep -q "$s" .got 2>/dev/null; then ok=
    for p in "" 20261121_ 20261120_ 20261122_ 20261123_ 20261119_; do
      if curl -sf -o "$f" "$B/hf_$p$s.png"; then ok=1; break; fi; done
    if [ -n "$ok" ]; then echo "$s" >> .got
      python3 -c "from PIL import Image; Image.open('$f').convert('RGB').save('jpg/${f%.png}.jpg',quality=90)"
    else echo "FAILED $n $s"; fi; fi
done
