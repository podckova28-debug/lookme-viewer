# ЧАТ «ЛИЧНОСТИ» — полный бриф (обновлено 04.12.2026)

> Этот документ самодостаточен: прикрепи его в любой новый чат — там всё, что нужно, чтобы продолжить работу.
> Часть 1 — про этот канал, часть 2 — общие правила (одинаковые во всех чатах).

# ЧАСТЬ 1. КАНАЛ

## Канал
- Название: **Legends Retold** (@legendsretold-y6j, создан 24.11.2026). Внимание: есть ещё несколько каналов с таким именем — в поиске нас найдут по @handle.
- Формат: **«The Entire Life of <ИМЯ> (<интрига>)»** — одна жизнь от рождения до смерти, 6–10 мин.
  С «Наполеона» ролики делаются **в едином стиле «Еды и напитков»** (белый фон, тушь + акварель, человечек «you», пометки со стрелками —
  часть 2, §4); «you» — простой человек эпохи, которого задевает история героя (заправщик, ограбленный Бонни и Клайдом на $28).
  Ранние ролики (Распутин, Мусаси, Жанна, Чингисхан) — в комикс-стиле, их не переделываем.
- Ветка: **`claude/clever-keller-n0ul3i`**, папки `history/<герой>/`. Проверки: `history/qc/README.md` + `history/qc/check_episode.py`.
- Названия: имя героя — в начало («Genghis Khan: The ENTIRE Life in 10 Minutes»). Без шуток над смертью и насилием, легенды помечать.

## Оформление
Аватар: `handoff/avatars/people_1_profile.png` (профиль, переходящий в линию жизни) или `people_2_book.png`.
Описание канала (стоит сейчас):
```
The entire life of history's most unforgettable people, from birth to the final day, in about ten minutes.

Rasputin survived poison, bullets and an icy river, or so the legend says. Miyamoto Musashi fought more than sixty duels and won the most famous one with a carved wooden oar. Every episode of Legends Retold tells one complete life story in order: the childhood, the turning points, the enemies, the legends and the truth behind them.

Real dates. Real sources, listed in every description. Legends are marked as legends. Visuals and narration are made with AI tools.

A new life story every day. Subscribe and see the whole life, one person at a time.
```
Ключевые слова канала:
```
biography, biography documentary, biographies, life story, biography of famous people, historical figures, famous historical figures, historical figures brought to life, history documentary, history explained, animated history, entire life, history in minutes, true story, dark history, famous people in history, world history
```
Настройки: Education, английский, не для детей, раскрытие ИИ = ДА, 3 хэштега (#history первый), конечная заставка — подписка + другой герой.

## Готово (пакеты в `history/<герой>/upload/`)
| Ролик | Статус |
|---|---|
| Rasputin (10:17), Miyamoto Musashi (8:59), Joan of Arc, Genghis Khan | готовы (комикс-стиль); на канале: Распутин, Жанна, Чингисхан |
| Napoleon (9:57), Cleopatra (с анимациями), Vlad the Impaler, Tutankhamun, Bonnie & Clyde (5:50) | готовы (стиль «еды») |
| Shorts: Napoleon «wasn't short», Cleopatra «wasn't Egyptian», Dracula «was real (but not a vampire)» | готовы (`reel1/upload/`) |
| illuminati, assassins | тесты/заготовки, не публиковать |
На Legends Retold старые названия «The entire history of …» лучше переименовать в «<Имя>: The ENTIRE Life …».

## Структура папки героя (образец — `history/bonnie_clyde/`)
- `script.md`, `vo/p0.txt … p8.txt` (одна строка = один кадр), `shots.py` (STYLE, описания персонажей BON/CLY/…, `P[часть]`,
  `REF` → какие референсы подставлять, `CHAR` из `chars/jobs.txt`, `prompt(i)`, `request(i)`).
- `chars/` — листы персонажей (job id в `chars/jobs.txt`), их передаём в `medias` как image_references.
- `frames/jobs.txt`, `urls.txt`, `retry.txt`, `patches.txt`, `jpg/`, `anim/` (+`anim/jobs.txt`, `rejected/`), `anim_up/` (апскейл), `dl.sh`.
- `make_video.py` — сборка: голос (scratchpad `health_out/<код>_pN/lNN_s0.wav`), SPEED 1.05, **ZOOM 0 (без зума — просьба пользователя)**,
  анимации из `anim_up/` с подгонкой цвета, белая вспышка между кадрами; музыка `history/music/secret_underscore_90s.mp3` через `drinks/music/mix_music.py`.
- `thumbs/`, `upload/`, `reel1/` (Shorts: `vo/`, `vframes/`, `vreel_video.py`, `upload/`).
- Проверка перед отправкой (`history/qc/check_episode.py history/<герой> --stage plan|frames|video …`) → `qc/QC_REPORT.md` без ❌ + ручной просмотр.

## Голос канала
Chatterbox, опорный голос **Kokoro am_echo** (`canal_es/ep01/vo_v3/refs/kokoro_am_echo.wav`), exaggeration 0.4–0.5, cfg 0.5, temperature 0.7.
Японские, русские, французские имена — фонетически в тексте для TTS (Seijuro, Kojiro, Ganryujima перезаписывались).

## Уроки прошлых эпизодов
- Жанна: «a young king» без листа рисует другого человека → всех героев по имени + «(as in reference image)».
- Чингисхан: мальчик то в колодке, то без → план `CONTINUITY` до рисования.
- Тутанхамон: одна дверь то с печатями, то гладкая → `LOCATIONS` + anchor-кадр.
- Бонни и Клайд: стрелки упирались не туда → «стрелка указывает на названное и останавливается с зазором».
- Мусаси: неверные иероглифы, европейский боккен, пальмы, флаг на повязке, асфальт, Токийская башня в 1930-х — всё ловится проверкой эпохи.

## Следующие герои (vidIQ, спрос высокий)
Nikola Tesla, Frederick Douglass, Lord Byron, Ivan the Terrible, Hernán Cortés, Mata Hari, Alexander the Great, Julius Caesar,
Marie Antoinette, Al Capone, Billy the Kid, Blackbeard (связка с ромом). Темы империй — не здесь, для них отдельный чат.
