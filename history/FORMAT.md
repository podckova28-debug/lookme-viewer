# Формат «The ENTIRE History of X in N Minutes» (по Archive in Minutes, разбор ролика Gestapo, pbIzG1QvoWs, 475K)

Источник: vidIQ video_watch + транскрипт (12:28, ~1900 слов, ~155 слов/мин).

## Структура
- 0:00–0:18 холодное открытие: одна маленькая человеческая история с жёстким финалом (вдова рассказала анекдот → донос → казнь),
  затем тезис: «This is the entire history of X — and how <парадокс>».
- 10–12 глав по 50–120 с. Название главы — один предмет или образ: The Stamp, The Chicken Farmer, The Letters, The Pillar, The Bend,
  The Orchestra, The Briefcase, The Ruins, The Cellar. Титр главы: жёлтый жирный текст с чёрной обводкой и красной полосой под ним.
- Каждая глава кончается крючком на следующую («But Göring is about to lose his police to a man who once ran a chicken farm.»).
- Призыв подписаться один раз, на ~3:40, сразу встроен в крючок («…subscribe. Because in 1939, one man told no one…»).
- Финал возвращается к открытию (письма соседей) и заканчивается афоризмом («The Gestapo was never large. The people who wrote to it were many.»).

## Текст
- Настоящее время, третье лицо, без «you», без шуток. Короткие фразы, много точных дат, имён и чисел.
- Микро-клиффхэнгеры в конце предложений («…and he does.», «She is beheaded.»).
- Темы подаются как триллер/охота: часы и минуты до взрыва, имена предателей.

## Картинка
- Комикс/графический роман: жирный чёрный контур, cel-shading, приглушённые исторические цвета (олива, сланец, коричневый), ночные сцены синие с тёплым светом окон.
- Повторяющиеся персонажи узнаваемы от кадра к кадру.
- Смена картинки каждые 3–5 с; прямые склейки. У них есть медленные наезды/панорамы и параллакс — нам наезды не нравятся, используем статику + редкие анимации.
- Даты — на календарях, табличках, заголовках газет; карты на пергаменте с красными булавками и нитками.

## Звук
- Мужской документальный голос, ровный, драматичный, ~155 сл/мин.
- Тихая тревожная подложка (синт-пэды, тиканье, струнные на пиках) + шумы: печатная машинка, штамп, щелчок затвора, шаги, взрыв.

## Обложка
- Один персонаж слева с «говорящим» предметом, место за ним, светлое небо; справа сверху огромное название жирным шрифтом с засечками,
  под ним годы «1925 – 1945», маленькая эмблема.

## Как получить их рисовку (проверено на «Иллюминатах», v2)
GPT Image 2.6, quality high, 16:9, две их обложки как image_references (только стиль и раскладка, не содержание).
Промпт: «clean editorial comic style, even medium-weight black outlines, flat muted colours, minimal cel shading, no dramatic lighting,
pale light-blue sky, calm simple background; title: huge heavy black slab-serif letters with a thin white outline top right, years below
in bold condensed serif, small black circle emblem». Без референса модель рисует слишком «живописно» и контрастно (v1 отклонён).

## Надписи в нашем видео (утверждено)
- Шрифт Bebas Neue, всё заглавными, белая заливка, чёрная обводка, мягкая тень, неровная красная полоса снизу, вверху по центру.
- Титры глав тем же стилем, крупно по центру, картинка не затемняется.
- Подписи с фактами (имена, даты, числа) почти на каждом кадре, 1–4 слова.
- Без разделителей-точек «·» и прочих «ИИшных» значков; если нужно два факта — запятая или «AND».

## Cost rules (Dec 2026)
- One picture per script line, BUT neighbouring lines about the same scene share one picture (`REUSE = {line: source}` in shots.py; make_video maps it). A shared picture just holds across both lines: no white flash between them (user: a repeat after a flash looks odd). Target ≈ 80–90 generated frames per 6-min episode instead of 120.
- Before generating, check the storyboard logic: clothes fit the place (prison uniform in prison), people visible in moving vehicles, no extra people, the note's arrow points toward the named thing and stops short, no real-celebrity likeness.
- 2 animations per episode (stick figure only), 2 thumbnail options.

## Stick-figure look (user, Dec 2026)
- All people are drawn like the Joan of Arc thumbnail stickman (`joan2/thumbs/t7.png`, job e13ba7e4-6f48-456f-b37a-6025a288115e): big plain white round head with a simple ink face, arms and legs as thin black ink lines, small round white hands, only minimal clothes on the torso (no full baggy suits, no cartoon gloves, no chubby bodies).
- Character reference sheets are made FROM that picture as a style reference, so every frame inherits it. Don't make chubby "mascot" refs (the Capone refs were too different).
- Thumbnails repeat the style and layout of the Joan one (white background, black brush title on the left, red stroke, one big stickman on the right), but with their own scene and props, not a copy.
- Review: no repeated picture far from its first use (REUSE only between neighbouring lines), and check every hand and limb at full size.
