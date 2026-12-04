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
