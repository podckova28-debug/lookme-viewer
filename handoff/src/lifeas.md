# ЧАТ «LIFE AS» — полный бриф (обновлено 04.12.2026)

> Этот документ самодостаточен: прикрепи его в любой новый чат — там всё, что нужно, чтобы продолжить работу.
> Часть 1 — про этот канал, часть 2 — общие правила (одинаковые во всех чатах).
> **Важно: у Life As свой стиль картинки (плоский вектор в духе Dinzo) — §4 части 2 («тушь + акварель») сюда НЕ относится.**
> Остальное из части 2 (кадры, мутации, голос, монтаж, Shorts, загрузка, YouTube) действует.

# ЧАСТЬ 1. КАНАЛ

## Канал
- Название: **Life As** (рабочее имя проекта — Hardo). Handle: @lifeas / @lifeas.tv / @yourlifeas.
- Формат: **«Your Life as a <РОЛЬ> (in <ЭПОХА>)»** / «Why It's So Hard to Be a …» — анимированная объяснялка от 2-го лица, 6–10 мин:
  зритель проживает чужую работу/жизнь (часы, деньги, опасности, маленькие победы, почему почти никто не выдерживает).
- Ветка: **`claude/life-as-next`**, папка `hardo/`: `pipeline/` (сборка и проверка), `ep3/` Teacher, `ep4/` Line Cook, `ep5/` Plague Doctor
  (сценарий с источниками, blocks.json, метаданные, план кадров — кадры и сборка ещё не сделаны), `hub/` (страница-хаб, эпизоды 1–2 — только там).

## Стиль картинки (свой)
Префикс промпта: «flat vector illustration, Dinzo-style animated explainer, pure white background, thick black outlines,
limited palette (<3–4 цвета эпизода>), simple round-eyed characters, no text, 16:9». Главный герой «you» — один лист-референс на все кадры
(у ep5: чумной доктор в вощёном плаще, шляпа, стеклянные глаза, клюв, трость). Подписи и стрелки рисует код (`assemble_ep.py`, шрифт PatrickHand),
а не модель. Короткие клипы-оживления (Wan) — только ключевые моменты. Проверка каждого кадра: руки/пальцы, анахронизмы (молнии, пуговицы,
электрический свет, печатные вывески), «фальшивый» текст, подписи не на лицах. Кадры генерировать дешёвой моделью (часть 2, §3).

## Конвейер
- `script.md` (источники обязательны) → `blocks.json` (реплики по блокам) → `plan.json` (кадры на блок, подписи со стрелками) → `frames/*.png`, `clips/*.mp4`.
- Голос: Chatterbox + **Kokoro bm_george**, темп ×1.2 (в `plan.json` `tempo`), пауза 0.4 с; `voice/NN.mp3`.
- Сборка: `python3 hardo/pipeline/assemble_ep.py <имя>` (Ken Burns по кадрам, подписи со стрелками, клипы, SRT, нормализация громкости).
- Проверка: `python3 hardo/pipeline/qa_check.py hardo/epN` — 22 пункта (контейнер, синхрон, SRT, белый фон, подписи на белом, стрелки,
  дрейф клипов, громкость, обложки); любой FAIL = не отправлять. Отчёт `qa_report.md`.
- Метаданные: `youtube_metadata_epN.md` (название + 2 для A/B, обложка, описание с источниками, главы, теги).

## Оформление
Аватар: `handoff/avatars/lifeas_2_door.png` (приоткрытая дверь) или `lifeas_1_totem.png`.
Описание канала:
```
Step into someone else's life for ten minutes.

What is it really like to be a line cook on a Friday night, a teacher in October, a medieval peasant, a Roman legionary or a deep-sea diver? Every video puts YOU in their shoes: the hours, the money, the dangers, the small wins and the reasons almost nobody lasts.

Animated, honest and based on real data and real stories.
New lives every week.
```
Ключевые слова канала:
```
your life as, your life as a, your life as every rank, in their shoes, pov story, why it sucks to be, why it's so hard to be, a day in the life, life as a, hardest jobs, worst jobs, jobs explained, animated story, animated explainer, immersive history, what it's like to be
```
Настройки: Education (или Entertainment), английский, не для детей, раскрытие ИИ = ДА, хэштеги #yourlifeas #animation #jobs.
Обложка: белый фон, герой в стиле Dinzo, текст Bebas Neue белыми заглавными на красной полосе (ep5: «DON'T TOUCH ANYONE»).

## Данные vidIQ (поисков/мес, конкуренция)
your life as 750K/57, your life as a 352K/55, why it sucks to be born as 241K/71, your life as every rank 201K/49, in their shoes 182K/46,
why it sucks 125K/69, pov story 100K/43, your life as alexander the great 36K/46, your life as nikola tesla 25K/47,
your life as a north korean 22K/44, immersive history 8K/41.
Вывод: «Your Life as …» больше и легче, чем «Why it sucks …»; хорошо идут роль + эпоха и «Every Rank in …».
Outliers: «Your Life as Every Rank in Delta Force» (5K подп., 124K), RU «Твоя жизнь на каждом ранге в самурайской Японии» (2,6K, 489K).

## Следующие темы
Ep5 Plague Doctor (доделать кадры и сборку), Every Rank in a Samurai Army, Every Rank in the Roman Legion, Life as a Medieval Peasant,
Life as a Victorian Chimney Sweep, Life as a Pirate (связка с ромом), Life as a Deep-Sea Fisherman, Life as an Air Traffic Controller.
Не пересекаться с каналом «Личности»: там «Entire Life of <имя>», здесь — роли и профессии, не конкретные люди.
