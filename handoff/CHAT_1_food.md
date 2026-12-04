# ЧАТ «ЕДА И НАПИТКИ» — полный бриф (обновлено 04.12.2026)

> Этот документ самодостаточен: прикрепи его в любой новый чат — там всё, что нужно, чтобы продолжить работу.
> Часть 1 — про этот канал, часть 2 — общие правила (одинаковые во всех чатах).

# ЧАСТЬ 1. КАНАЛ

## Канал
- Название: **History on the Menu** (YouTube: HistoryOnTheMenu). Язык роликов — английский. Новый канал (старт конец ноября 2026).
- Формат: **«The Entire History of <БЛЮДО/НАПИТОК> (<интрига>)»**, 5–7 мин, рассказ от 2-го лица («You are in a café in Paris, 1890…»),
  весёлый тон, рисованные кадры в едином стиле (часть 2, §4). Эталонный эпизод — **KETCHUP**.
- Ветка: **`claude/food-drinks`**, папки `drinks/<тема>/`. Правила стиля: `drinks/STYLE.md`, проверка мутаций: `drinks/QA_FRAMES.md`.

## Оформление (уже настроено на канале)
Аватар: `handoff/avatars/food_1_glass.png` (бокал со слоями-эпохами) или `food_2_fork_glass.png`.
Описание канала:
```
The entire history of the things we drink and eat, told in a few minutes.

Why was absinthe banned for 95 years? How did a waste product of sugar become the drink of navies and pirates? What did Vikings really drink? Every episode takes one drink or dish and follows it through wars, empires, scandals, myths and the people who made it famous.

Hand-drawn animated history, real sources, no boring lectures.
New episodes every week: drinks, food, and the strange stories behind them.

Subscribe and pour yourself something.
```
Ключевые слова канала:
```
food history, history of food, drink history, history of drinks, history of alcohol, alcohol history, food and drink history, history documentary, history explained, animated history, history facts, history of everyday things, origin of food, food documentary, drinks explained
```
Настройки: Education, английский, **не для детей** (алкоголь), раскрытие ИИ = ДА, 3 хэштега (первый #history).

## Готово (пакеты в `drinks/<тема>/upload/`, Shorts в `reel1/upload/` или `short1/upload/`)
| Ролик | Shorts / Reel |
|---|---|
| The ENTIRE History of Absinthe (6:38) | «A million litres of absinthe into the river» |
| The ENTIRE History of Rum (7:27) | «Nelson's Blood» |
| The ENTIRE History of Mead (5:27, старый формат) | — |
| The Entire History of KETCHUP (5:21) — эталон | «Ketchup was invented without tomatoes» |
| The Entire History of GIN (v2 — правильная версия) | «In old London, you could buy gin from a cat» |
| The Entire History of COFFEE (6:17, «BANNED by a SULTAN») | «The Coffee Sniffers» |
| The Entire History of FRENCH FRIES | — |
| The Entire History of the HAMBURGER («NOT from HAMBURG») | «13 Weeks of Hamburgers» |
Анонс в конце гамбургера: следующий — **FRIES** (уже есть). Ром на канале продавать через пиратов/флот («…Rum: The Drink of Pirates and Navies»).

## Структура папки эпизода (образец — `drinks/hamburger/`)
- `vo/p0.txt … p8.txt` — сценарий: одна строка = одна фраза = один кадр (текст уже в TTS-виде: числа словами, без «often»).
- `shots.py` — `STYLE`, сквозная шутка (комментарий вверху), `SHOTS` (part, line, описание, пометка), `prompt(i)`; `python3 shots.py` сверяет число кадров со строками.
- `batch.py 13 24 [доп. номера]` — печатает JSON для `generate_image_batch` (поменять модель на `gpt_image_2_5`, quality `low`).
- `frames/jobs.txt`, `frames/urls.txt`, `dl.sh` (скачать и сделать jpg), `sheet.py` (листы для просмотра), `frames/old/` — заменённые кадры.
- `<тема>_video.py` — сборка: голос из `bur/p*/l*.wav` (scratchpad), `picks.txt` (выбор сидов), наезд/отъезд ZOOM 0.06 при рисунке на 92 % холста.
- `drinks/music/mix_music.py` + `tavern_bed_90s.mp3` — музыка, −15 LUFS.
- `thumbs/` — 3+ обложки, `upload/` — видео, обложка, README. `reel1/` — Shorts (`vo.txt`, `vframes/`, `vreel_video.py`, `upload/`).

## Голос канала
Chatterbox, опорный голос **Kokoro bm_fable** (`voices/refs/kokoro_bm_fable.wav`), exaggeration 0.5, cfg 0.5, temperature 0.7.
Фонетические замены (пример абсента): Pernod → «Pair-noh», louche → «loosh», thujone → «thoo-jone», l'heure verte → «lur vairt».

## Данные vidIQ (поисков/мес, конкуренция 0–100)
food history 227K/58, history of coffee 116K/63, history of food 113K/58, american food history 65K/37, history of alcohol 34K/53,
history of wine 30K/47, pirate history 26K/45, age of sail 15K/32, history of beer 12.5K/50, coffee facts 11.5K/40, history of absinthe 3.9K/34;
«history of rum» < 750. Работает: «The (ENTIRE) History of [блюдо]» с драмой; «Every [X] Explained»; забытая «бедняцкая» еда.

## Следующие темы
Pizza, Ramen, Chocolate, Tea, Wine («the drink safer than water»), Beer, Vodka, Hot Sauce, Sushi, Coca-Cola/Pepsi (без логотипов),
Every Pasta Explained, Poor Man's Dinners. Из ролика в ролик — одна отсылка к прошлому эпизоду (кетчуп ↔ гамбургер ↔ картошка фри).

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
