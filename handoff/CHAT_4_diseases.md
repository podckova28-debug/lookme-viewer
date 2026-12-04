# ЧАТ «БОЛЕЗНИ» — полный бриф (обновлено 04.12.2026)

> Этот документ самодостаточен: прикрепи его в любой новый чат — там всё, что нужно, чтобы продолжить работу.
> Часть 1 — про этот канал, часть 2 — общие правила (одинаковые во всех чатах).

# ЧАСТЬ 1. КАНАЛ

## Канал
- Название: **Catching History** (новый канал **@catchinghistory**). Не путать со старым @catchinghistories — тот брошен из-за накрутки.
- Ветка: **`claude/diseases-fresh`**, папка `channel/diseases/`. Инструменты: `channel/diseases/tools/` (QC.md, qc.py, review.py,
  build_whatif.py, mix_music.py, sprite.py). Музыка и шрифты — `channel/diseases/music/`, `channel/diseases/fonts/`.
- Озвучки старых эпизодов (plague, cholera, smallpox, spanish flu, scurvy, rabies, tb, malaria, leprosy, polio, typhus, yellow fever, measles,
  whatif01_cholera) лежат в ветке `claude/clever-keller-n0ul3i`, папка `voices/`.

## Три формата
1. **«The Entire History of <БОЛЕЗНЬ>»** — в едином стиле «Еды и напитков» («ketchup format», часть 2, §4): рассказчик + человечек «you»,
   сквозная шутка, одна строка = один кадр, лёгкая «стикерная» анимация кадров (pop-in, покачивание, вздрагивания — в `timeline.py`).
   Папки `<болезнь>_ketchup/`: `plan.py` (строки + кадры), `frames.json`, `jobs.txt`, `urls.txt`, `timeline.py` → `timeline.json`,
   сборка `tools/build_whatif.py timeline.json out.mp4`, `thumbs/`, `upload/`, `short1/` (Shorts).
2. **«What Happens If You Catch <БОЛЕЗНЬ> in <ГОД>?»** — от 2-го лица, герой-человечек проживает болезнь; персонажи и места по `bible.json`,
   строгая проверка мест и порядка (`tools/QC.md`: qc.py — повторы, резкие зумы, синхрон, совпадение мест с образцом; review.py — ручной
   просмотр каждого кадра целиком и по четвертям с хэшем файла).
3. **Списки-рейтинги** («What Dying From Every Medieval Disease Felt Like», 10 болезней от «досадной» до «худшей») — в стиле ketchup.

## Готово (пакеты в `channel/diseases/<эпизод>/upload/`)
| Ролик | Shorts |
|---|---|
| The Entire History of TUBERCULOSIS | «They dug her up to stop a vampire» |
| The Entire History of SCURVY | «The lemon everyone ignored» |
| The Entire History of SMALLPOX | «A cow beat smallpox» |
| What Dying From Every Medieval Disease Felt Like (6:09) | — |
| What If #1 Cholera, #2 Black Death 1348, #3 Rabies 1885, #4 Consumption 1850 | — |

## Оформление
Аватар: `channel/diseases/avatar_800.png` (баннер `banner_2560x1440.jpg`); запасные — `handoff/avatars/disease_1_hourglass.png`, `disease_2_lens.png`.
Описание канала:
```
The diseases that shaped history, and what they would do to you.

The Black Death, cholera, smallpox, the Spanish flu: every episode tells the whole story of one disease, from the first victims to the cure, and the strange, brave and terrible things people did to survive it. In our "What Happens If" series, you catch it yourself, and find out what your body would go through, then and now.

Animated, science-checked, with real sources in every description.
New episodes every week.
```
Ключевые слова канала:
```
history of medicine, disease history, black death, plague, bubonic plague, pandemic, pandemics in history, cholera, smallpox, tuberculosis, malaria, spanish flu, what happens if you, what happens if you catch, dark history, medical history, history documentary, animated history, science explained, epidemics
```
Настройки: Education, английский, не для детей, раскрытие ИИ = ДА. **Никаких медицинских советов** — «This video is history, not medical advice.»
Источники — в закреплённом комментарии.

## Голос
- Рассказчик: Chatterbox, **Kokoro bm_george** (`voices/refs/kokoro_bm_george.wav`), exaggeration 0.45 (What If — 0.5), cfg 0.5.
- Болезнь-злодей (если есть): `voices/refs/role_*.wav` (cholera — role_cholera_fable, exaggeration 0.85, cfg 0.4 + эффекты chorus/phaser/lowpass).
- Фонетика: Vibrio cholerae → «Vibree-oh koler-eye», diarrhoea → «diarrhea». Промежуточные пробы голоса пользователю не отправлять.

## Данные vidIQ (поисков/мес, конкуренция)
black death 150K/58, plague 66K/71, infection 32K/58, pandemic 31K/52, disease 28K/69, malaria 21K/56 (растёт), tuberculosis 18K/49,
bubonic plague 15K/51, smallpox 11K/52, what happens if you 94K/64, dark history 551K/57 (1,6 млн по другой выборке), world history 376K/52.
«history of diseases» почти не ищут → в названиях само название болезни.

## Следующие темы
What If: malaria, scurvy, smallpox, leprosy, Spanish flu 1918, yellow fever, typhus. Entire History: Black Death, Cholera, Malaria, Leprosy,
Spanish Flu, Polio, Rabies. Рейтинги: «Every Victorian Disease», «Every Disease on a Pirate Ship» (связка с ромом).

---

# ЧАСТЬ 2. ОБЩИЕ ПРАВИЛА ДЛЯ ВСЕХ КАНАЛОВ (одинаковы во всех чатах)

## 1. Жёсткие правила (нарушать нельзя)
- Отвечать пользователю **по-русски**, коротко и по делу. Тексты роликов — **на английском**.
- **Ничего не публиковать самим.** YouTube и Instagram выкладывает пользователь. Мы готовим пакет:
  видео ≤ 100 МБ, обложка 1280×720, README (название, описание, таймкоды, теги, настройки, закреплённый комментарий).
- **Никакой накрутки**: сервисов раскрутки, покупных просмотров и подписчиков, взаимных подписок.
  Старый канал Catching History (@catchinghistories) погиб именно из-за этого (±13–19 тыс. подписок/отписок в день).
- Не делать ИИ-«персон», которые выдают себя за реальных людей. Не изображать реальные организации и бренды (логотипов нет).
- Каждый ролик: раскрытие ИИ на YouTube (**Altered or synthetic content = ДА**), в Instagram — «AI info».
- **Голос**: только Chatterbox (MIT) с синтетическими опорными голосами Kokoro-82M (Apache-2.0).
  Не клонировать голоса реальных людей. Не использовать OmniVoice (некоммерческая лицензия).
  **Кредиты Higgsfield на озвучку не тратить.**
- В тексте для TTS **никогда не писать «often»** (Chatterbox читает плохо) — писать «offen» или перефразировать.
  Числа и годы — словами («eighteen eighty-five»). Трудные имена — фонетически.
- Личные данные пользователя (почта и т. п.) никуда не передавать.
- Без крови, трупов и жестокости в кадре: смерть и насилие только намёком. Серьёзные события — без шуток и мультяшных лиц.
- Без медицинских советов (лечение — только как история).
- Git: работать в своей ветке, **без force-push**, PR не создавать без просьбы. Коммиты с подписью
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` и `Claude-Session: <ссылка своей сессии>`.

## 2. Где всё лежит
- Репозиторий: **podckova28-debug/lookme-viewer**. У каждого канала своя ветка (см. часть 1).
- Контейнер облачной сессии **временный**: всё, что не закоммичено и не запушено, пропадает при перезапуске
  (venv с Chatterbox, скачанные PNG, промежуточные wav). Поэтому:
  - коммитить и пушить после каждого этапа (сценарий → кадры jpg → голос → видео → пакет);
  - в git класть jpg-копии кадров (`frames/jpg/`), а не тяжёлые PNG; финальное видео ≤ 100 МБ (лимит GitHub);
  - тяжёлое (PNG, сегменты, wav) — в scratchpad; job id всех генераций — в `frames/jobs.txt` и `urls.txt`
    (по ним всё можно скачать заново без новых трат).
- Шрифты: `history/fonts/` (BebasNeue, PatrickHand — рукописный, как пометки в кадрах). Музыка: `drinks/music/tavern_bed_90s.mp3`,
  `history/music/secret_underscore_90s.mp3`, `channel/diseases/music/` (в ветке болезней). Микс: `drinks/music/mix_music.py`.
- Опорные голоса: `voices/refs/` (kokoro_bm_george, kokoro_bm_fable, kokoro_bf_emma, kokoro_am_michael, kokoro_bm_daniel,
  kokoro_bm_lewis, role_*.wav для злодеев-болезней); kokoro_am_echo и др. — `canal_es/ep01/vo_v3/refs/`.
- Аватарки каналов: `handoff/avatars/` (по 2 варианта, превью `preview_all.jpg`).

## 3. Генерация кадров (Higgsfield)
- **Модель: `gpt_image_2_5`, quality `low`, aspect_ratio `16:9` — 0,25 кредита за кадр** (вариант flare по умолчанию).
  С 23.11 модель `gpt_image_2_6` подорожала до 0,75 за кадр при том же качестве — её **не использовать**
  (сравнение 1.12: стиль одинаковый, у 2.5 чуть хуже крупные надписи на вывесках — их проверять внимательнее).
- Перед большой партией: `balance` и `estimate_image_cost` (цены меняются). Бюджет ролика ≈ 120 кадров + 10 переделок + 3 обложки ≈ 33 кредита.
- Партии по 12 (`generate_image_batch`), ожидание `jobs_wait`, ссылки вида
  `https://d8j0ntlcm91z4.cloudfront.net/user_35NOdNk1NKtyC7RbzyCbNu39KlI/hf_YYYYMMDD_HHMMSS_<jobid>.png`.
  Скачивание — `dl.sh` (png → `frames/jpg/fNNN.jpg`, quality 90). Модель отказала (nsfw) — перефразировать безопаснее, не повторять тот же текст.
- Персонажи и места: лист персонажа (character sheet) или удачный кадр (job id) передаётся в `medias` как
  `{"role":"image_references","value":"<job_id или media_id>"}`. В тексте: «NAME (as in reference image): …» и полное описание внешности.
  Каждый промпт самодостаточен: никогда не «тот же человек», а заново полное описание.
- **Анимации** (оживить кадр, kling3 turbo, ≈1,5 кредита/с, минимум 3 с): только после полной проверки кадра,
  максимум 1 клип на главу, только ключевые моменты (лучше всего — человечек «you»). После клипа — лист из 6 кадров клипа
  и повторная проверка (рука не должна «плыть», пометка/стрелка не должна исчезать). Клип апскейлить до 1080p
  и подгонять цвет под исходный кадр; клип должен покрывать весь отрезок (без застывшего хвоста).
  Если кредитов мало — анимации не делаем, это необязательно.

## 4. Единый стиль картинки (все каналы, кроме Life As)
Эталон — ролик «The Entire History of KETCHUP» (5:21, 122 кадра).
- **Белый фон; тушь + тонкая штриховка + мягкая акварель; тёплая палитра + 1–2 акцентных цвета на эпизод;
  весёлый, слегка юмористический тон.** Рисунок вырезан на белом, но **крупный** (занимает бо́льшую часть кадра).
- **Человечек «you»**: тонкое чёрное тело-линия, круглая белая голова, глаза-точки, простые руки-варежки,
  ровно 2 руки и 2 ноги; в каждом эпизоде у него «костюм» эпохи (шляпа, капюшон, кепка). Появляется хотя бы раз в минуту (12–18 кадров).
- **Рукописная пометка маркером + стрелка** на ~60 % кадров; даты и числа — в пометках.
- Ритм: ~1 из 5 кадров простой (один предмет / человечек / табличка), ~1 из 4 — плотная сцена, остальные средние (1–3 персонажа).
- Цели по метрикам: 2,3–2,8 с на кадр, 185–195 слов/мин, 20–25 % строк — короткие панчлайны (≤ 3 слов), 4–7 вопросов зрителю,
  насыщенность цвета 0,4–0,5 (не серо-голубое), громкость −15 ± 0,5 LUFS.

### Шаблон промпта (копировать в `shots.py`)
```python
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, "
         "<ACCENT COLOURS> accents, playful humorous cartoon tone; cut out on white, lots of white space. "
         "<ЭПОХА И МЕСТО>: no modern objects, no smartphones, no plastic, no flags, no gore, no blood, no dead bodies. ")
YOU = "stick-figure 'you' (as in reference image) <костюм эпохи>"
OBJ = "; still life, objects only: no people, no faces, no hands"
NEG = (" Anatomically correct people: every person has exactly one head, two arms, two hands, two legs and five fingers per hand;"
       " no extra or floating limbs.")
# SHOTS: (part, line, description, note) — ОДНА строка сценария = ОДИН кадр
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    note = (f" Handwritten marker note '{n}' with ONE simple clean arrow (one smooth stroke, one arrowhead, no underline) placed loosely "
            f"beside the thing the note refers to: the arrow points toward it and stops short with a clear gap, never touching it."
            if n else " No handwritten notes.")
    note += (" Stick figure = simple white round-headed stick figure with dot eyes, exactly two arms and two legs; it is the only stick figure."
             if "stick-figure" in d else " No stick figures.")
    extra = " Only what is described: do not add extra people or objects. No brand logos."
    if refs(i): extra += " Reference images show the named people: draw each with exactly that face, hair, clothes and shape."
    return STYLE + d + "." + note + extra + ("" if "objects only" in d else NEG)
```
Запрос: `{"model":"gpt_image_2_5","aspect_ratio":"16:9","quality":"low","use_unlim":False,"prompt":prompt(i),"medias":[...]}`.
В `__main__` — проверка, что число кадров в каждой части = числу строк в `vo/pN.txt`.

### Правила пометок и стрелок (из ошибок)
- Стрелка указывает **на то, что названо в пометке** (число → на пересчитываемую вещь, имя → на человека); одна чистая линия,
  останавливается с зазором, ничего не перечёркивает. Неверная стрелка = переделка кадра.
- Не дублировать текстом то, что уже нарисовано в кадре. Пометки и подписи не закрывают лица.
- Нижние ~22 % кадра закрывают субтитры YouTube: подписи и плашки не ниже 76 % высоты.
- Подписи-оверлеи (если есть): **Bebas Neue, белые заглавные, чёрная обводка, неровная красная полоса снизу**;
  без разделителей «·» и прочих «ИИшных» значков (два факта — через запятую или AND).

## 5. Мутации и ошибки кадров: как не допустить и как ловить
### 5.1 Профилактика в промпте (самое важное)
- В каждом кадре с людьми — фраза про анатомию (NEG выше) и **«Only what is described: do not add extra people or objects.»**
- Чем меньше людей, тем меньше ошибок. Средний план, вся фигура в кадре; одно простое действие на человека,
  поза описана явно (где каждая рука и что держит); люди не касаются друг друга руками; фигура не «прорастает» в мебель
  («сидит на стуле перед столом», а не «за столом»). Если руки не нужны — «visible only from the chest up, both hands hidden behind the podium».
- Предметные кадры — «objects only, no people, no hands, no faces» (иначе модель добавит людей).
- Запреты эпохи в STYLE: флаги, асфальт, современные башни, электрический свет, телефоны, читаемый «мусорный» текст,
  постройки не того времени (Эйфелева башня до 1889, Токийская башня в 1930-х и т. п.). Общий стиль не должен тащить предметы одной эпохи в другую.
- Иероглифы и надписи на чужих языках — только если точно проверены (была ошибка с неверными кандзи); лучше «no readable text».

### 5.2 План непрерывности ДО рисования
- В `shots.py`: `CONTINUITY` — что на герое и при нём в каждом отрезке (одежда, раны, оружие, возраст, время суток, кто рядом)
  и `LOCATIONS` — описание каждой локации (стены, двери, свет) + ANCHOR-кадр; все кадры сцены рисуются с референсом на этот anchor
  (или как правка образца: «Edit the FIRST reference image. Keep the room EXACTLY… change ONLY the people»).
- Каждого повторяющегося исторического персонажа называть по имени + «(as in reference image)». Слова «a king», «a girl» без листа рисуют другого человека.
  Для второстепенного героя удачный кадр (job id) — лучший референс лица, чем общий лист с несколькими людьми.

### 5.3 Проверка — только глазами, по одному кадру, крупно
1. Быстрый первый взгляд: листы 4×3 / 6×6 с номерами — композиция, лишние люди и животные, анахронизмы, неверные даты и текст.
2. **Обязательно**: каждый кадр с людьми — отдельно, в полный размер (≥1280 px) и по четвертям с увеличением ×2 (руки, пальцы, лица).
   Чек-лист на КАЖДЫЙ кадр:
   - АНАТОМИЯ: у каждого одна голова, две руки от плеч, две кисти, 5 пальцев, две ноги; нет «двух левых рук», руки без плеча,
     рук, вросших в предметы; хват предмета возможен; у животных правильное число ног (была корова с 5 ногами).
   - ПРЕДМЕТЫ: нет дублей (два меча), ничто не проходит сквозь тело, мебель на своих местах.
   - ЭПОХА: одежда народа и предметы своего времени.
   - СЮЖЕТ: кадр показывает то, что звучит в этот момент; совпадает с соседними кадрами (кто где, во что одет).
   - ТЕКСТ И СТРЕЛКИ: надписи верные, стрелка указывает на названное.
3. **Строгий аудит отдельным агентом** (обязателен; 2 агента по ~60–70 кадров — длинный прогон хуже проверяет начало). Бриф агенту:
   «For every person trace each arm shoulder→hand: flag 3+ arms/hands, two left or two right hands, a hand not attached to an arm,
   an arm without upper arm, extra/missing/fused fingers, hands merged into objects, broken limbs, duplicated heads. Also flag impossible
   objects, garbled big text, anachronisms, arrows not pointing at what the note names. Previous audits missed obvious errors — be strict,
   when in doubt flag. Output: BAD: NN – reason, then OK: list.» Аудит обычно находит ещё 4–8 плохих кадров из 120–140.
4. Порог «переделать»: то, что зритель заметит при обычном просмотре (лишняя/кривая рука или нога, сломанное лицо, чужой персонаж,
   анахронизм, кадр не про то, что звучит). Мелочи фона — ок.
5. Исправление: переписать промпт (меньше людей, руки вне кадра, предметный кадр), сгенерировать 1–2 варианта, обновить `shots.py`,
   `jobs.txt`/`urls.txt`, старый кадр — в `frames/old/` (для истории). Собирать видео только после этого.
6. После сборки — второй проход: стоп-кадр каждой склейки готового видео вместе с подписями (листы `qc/cuts_*.jpg`) + послушать начало, середину, конец.
**Ролик, кадры и обложку не отправлять пользователю, пока проверка не пройдена.**

## 6. Сценарий
- Холодное открытие от 2-го лица: «You are …» + год + место, парадокс, большое число, главный вопрос ролика.
- Одна фраза = одна строка = один кадр. Сухой юмор; короткий панчлайн (≤ 3 слов) каждые 4–5 строк.
- 9 частей `vo/p0.txt … p8.txt`, ~5–7 мин (≈ 1000–1300 слов). Каждая часть кончается крючком на следующую.
- Сквозная шутка (возвращается 3–5 раз) + 2 отсылки к открытию. Одна ссылка на прошлый эпизод в середине.
- Легенды помечать («legend says», «according to»). Источники — в описании или закреплённом комментарии.
- Финал: вопрос в комментарии + одна строка анонса следующего эпизода.

## 7. Голос (Chatterbox на CPU)
Установка в новом контейнере (≈10 мин):
```bash
uv venv -p 3.11 venv && . venv/bin/activate
uv pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
uv pip install "chatterbox-tts @ git+https://github.com/resemble-ai/chatterbox" "setuptools<81"
```
Синтез: `voices/tts_en.py lines.txt out_dir refs/<голос>.wav <exaggeration> <cfg>` (temperature 0.7, seed 0; одна строка → один wav, тишина обрезана)
или пакетный вариант `history/napoleon/vo/tts_batch.py` (части p0–p8, `SEED`, `ONLY="p3:4,p5:2"` для перезаписи).
Скорость ≈ 5 с CPU на 1 с звука — долгие прогоны запускать в фоне.
Проверка: faster-whisper small (свой venv), звук → 16 кГц; сравнить с текстом; плохие фразы перезаписать 3–4 сидами,
выбор — в `picks.txt` (`часть строка сид`). Типичные ошибки: имена (Pernod → «Pair-noh», Seijuro, Ganryujima), французские слова.

## 8. Монтаж
- Каждый кадр — ровно на свою строку голоса; паузы 0,22 с между строками, 0,5 с между частями, 1,5 с хвост в конце;
  темп 1.0–1.05 (`atempo`).
- **Рисунок никогда не обрезать.** Либо статика (в роликах о личностях пользователь попросил без зума), либо медленный
  наезд/отъезд ≤ 6 % при рисунке на 92 % холста. Короткая белая вспышка/мягкий переход между кадрами.
- Музыка — тихая подложка под голосом (`mix_music.py`), итог −15 LUFS; голос дополнен тишиной перед loudnorm,
  чтобы последняя фраза не обрезалась. Проверка: whisper по последним 8 с — анонс на месте.
- Титры глав (если есть) — Bebas Neue крупно по центру, без затемнения картинки.
- Кодирование: H.264 1080p, crf 23 (или битрейт ~1,5 Мбит/с), AAC; итог ≤ 100 МБ.

## 9. Shorts / Reels (из каждого длинного ролика)
- Одна самодостаточная история на 30–45 с, крючок в первой строке, вопрос в конце, «full story on the channel».
- 12–16 **отдельных вертикальных кадров 9:16** (не кроп горизонтальных) в том же стиле; 1080×1920.
- Субтитры: произносимые слова по 1–3, по таймингу слов (faster-whisper word timestamps), числа цифрами,
  в верхней трети (не под интерфейсом Shorts и не на лицах). Шрифт — Bebas Neue на красной полосе или рукописный PatrickHand.
- Тот же голос + музыка, −15 LUFS. Пакет: видео, обложка `cover_reel.jpg`, README (YouTube Shorts: название с #shorts, описание,
  теги, связанное видео; Instagram: подпись, хэштеги; закреплённый комментарий; раскрытие ИИ).
- Пример: `drinks/hamburger/reel1/` в ветке `claude/food-drinks` (`vreel_video.py`).

## 10. Обложки
- 3 варианта 1280×720 в `thumbs/`, лучший — `upload/thumbnail_1280x720.jpg`, остальные — для «Тест и сравнение» в YouTube.
- Формула: крупный рисунок в стиле ролика (1 герой/предмет) + огромная короткая фраза-интрига (3–5 слов: «HE WON WITH AN OAR»,
  «They WEREN'T Robin Hoods», «made from TRASH»). Фраза не повторяет название, а дополняет его.
- Проверить обложку так же, как кадры (руки, текст), и в маленьком размере (как на телефоне).

## 11. Пакет загрузки `upload/README.md` (шаблон)
```
# <Название> — пакет для загрузки на YouTube
- Видео: <файл>.mp4 — 1080p, M:SS, NN МБ, −15 LUFS. Обложка: thumbnail_1280x720.jpg (+ варианты в ../thumbs/).
## Название            (+ 2 запасных для A/B)
## Описание            (крючок 2–3 предложения → что будет → таймкоды 0:00… → Watch next → Sources → 3 хэштега, первый #history)
## Теги                (через запятую, без кавычек: тема, имя, эпоха, + общие ключи канала)
## Настройки           Education, английский, НЕ для детей, Altered or synthetic content = ДА, конечная заставка, плейлист
## Закреплённый комментарий (вопрос зрителю; источники, если не влезли в описание)
```
Таймкоды сверять с титрами глав в готовом файле (первый 0:00, не меньше 3 глав, каждая ≥ 10 с).

## 12. YouTube: настройки, алгоритм, график
- Канал и каждый ролик: **«Нет, не для детей»** (иначе рекомендаций взрослым почти не будет), язык видео/названия — английский,
  страна канала указана, категория Education.
- Новый канал без подписчиков: первые заметные показы обычно через 2–3 недели или после 8–10 роликов. Ничего не удалять и не перезаливать.
  Точка проверки — 3 недели / 10 роликов: если < 100 показов на ролик, менять упаковку (название, обложку) и темы.
- Через 48 ч после выхода: CTR (норма 4–10 %), средний % просмотра (≥ 40 % для 6–10 мин), график удержания. CTR < 3 % → новая обложка/название.
- Названия: то, что люди ищут, — в начало («Genghis Khan: The ENTIRE Life in 10 Minutes»), ENTIRE заглавными.
- Ключевые слова — через vidIQ (keyword_research), ключи канала задаются один раз (общие для ниши), под ролик меняются только название/описание/теги.
- График: длинные 3–4 раза в неделю (или ежедневно, если успеваем без потери качества), 22:00 МСК (= 14:00 Нью-Йорк);
  Shorts — каждый день, лучше в другое время (например 02:00 МСК). Свои просмотры со своего аккаунта алгоритму не помогают.
