# Chocolate — checklist of everything learned on earlier episodes

## Script / voice
- Only Chatterbox + Kokoro reference; "offen", never "often"; numbers spelled out; hard names written phonetically
  (Mock-teh-zoo-ma, Teh-noch-teet-lan, Ka-kow, Coon-raad van How-ten).
- Whisper QA on every line (ratio < 0.85 -> 4 seeds, best one). Listen for words that can be misheard (absinthe "anise" -> "anus").
- No age-restriction triggers (not an alcohol episode, but still: no binge/overeating gags, no "how to make" instructions).
- Facts checked: Ecuador 5,300 y; 1545 Nahuatl price list (tomato 1, avocado 3, rabbit 30, turkey hen 100); mud-filled fake beans;
  Bernal Diaz "about fifty jugs"; Columbus 1502; Cortes 1519; Benzoni 1575 "drink for pigs"; Maya delegation to Prince Philip 1544;
  Anne of Austria 1615; Brancaccio 1662 "liquidum non frangit jejunium"; London chocolate house 1657; van Houten 1828; Fry's 1847;
  Daniel Peter + Nestle 1875; Lindt conche 1879; Hershey 1900; D-ration "a little better than a boiled potato"; M&M's 1941;
  chocolate chip cookie 1938; ~5 Mt beans/yr; Swiss ~10 kg/person.
- Slavery / poverty part told plainly: no jokes, no cartoon faces, objects and landscapes only.

## Frames
- Rum/mead/vodka style: watercolour on white, stick figures with costume props, fast cuts (~2 s), running gags
  (BITTER -> SWEET dial, prices in beans, "the foam is the best part", Moctezuma's golden cup), callbacks in the finale.
- Same character = same props every time (Moctezuma: green quetzal feathers, turquoise, red-bordered cape; "you": white cloak in 1519).
- Every frame checked by an independent agent: mutations (hands, extra limbs, lines joining faces), wrong / misspelled text,
  anachronisms (no dollar signs before the US, no modern objects), logic vs its narration line and its neighbours.
- Notes in frames: dates and numbers must match the script exactly.

## Edit (new style)
- Content at 92 % of the canvas, upscaled (thumbnail() never enlarges) — zoom never crops.
- No jitter/"boil". Push-in/out, pop-ins, whip at chapter starts.
- "Written" notes only where OCR finds the shot's own note; everything else (eyes, scoreboards/dials, printed text on objects)
  goes to NO_WRITE after an agent checks the masks on every frame.
- AI clips (Grok Lite, 5 cr) only on object/simple frames; every clip reviewed (morphing, text warping, counts changing) — rejects become stills.
- Music bed, −15 LUFS, < 100 MB, check the last seconds (teaser) with Whisper.

## Package
- Thumbnail in the rum layout: the drink huge (~2/3 of the frame, close-up, cut by the bottom edge), small text top-left
  with a red underline, tiny stick figure bottom-left; check the layout.
- README + ALL texts in chat: title, description with chapters, tags, pinned comment, settings
  (not for kids, age restriction "No", AI disclosure YES).
- No shorts unless asked.
