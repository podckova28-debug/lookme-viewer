# Канал «Cutout Lives» — пакет для создания (15.12.2026)

Канал создаёте вы, публикуете тоже вы. Здесь всё, что нужно вставить.

## Название и handle
- **Название:** Cutout Lives. Нейтральное, из двух слов, отсылает к стилю «аппликация».
- **Handle:** @CutoutLives. По vidIQ на 15.12.2026 канала с таким названием нет.
- Формула роликов не меняется: «The Entire Life of <ИМЯ> (<интрига>)».
- Проверено в vidIQ 15.12.2026:
  - свободны: Cutout Lives, Inked Lives (по-английски «inked» значит «в татуировках»), Lifeprint и Lifeworks (это бренды, их не берём);
  - заняты: Paper Lives, Whole Lives (уже двое в той же нише), Lifelines, Lifespan, Lifetold, Storied (PBS, 1,1 млн).
  - The Entire Life Of тоже свободно, но пользователь попросил короче и нейтральнее.

## Аватар — `avatar_800x800.jpg`
Стикмен в двууголке выглядывает из золотой рамы на красном акварельном круге. Это тушь с акварелью, как в роликах. Читается и в маленьком кружке на 98 px.
Запасной: `src/av1.jpg` (человечек с книгой, из которой разворачивается лента времени).

## Баннер — `banner_2560x1440.jpg`
По бокам на ленте времени стоят герои разных эпох: царица, девушка-рыцарь, император на коне, изобретатель, лётчица, парень в водолазке.
В центре: «CUTOUT LIVES» на красном мазке и строка «WHOLE LIVES · ABOUT 7 MINUTES · NEW EVERY WEEK».
Название и строка под ним стоят в безопасной зоне 1546×423, поэтому видны на телефоне. Герои по краям видны на компьютере и на ТВ.

## Описание канала (Настройка канала → Основные сведения)
```
Entire lives, start to finish, in about seven minutes.

Napoleon, Steve Jobs, Cleopatra, Joan of Arc: the famous people everyone thinks they know, drawn as paper cut-out stick figures, with a little stick figure (that's you) caught up in their story.
Real dates, real sources, the myths checked, and a few jokes along the way.

New life story every week. Subscribe so you don't miss the next one.

Illustrations and narration are made with AI tools; scripts are researched and fact-checked against published biographies (sources in every description).
```

## Ключевые слова канала (Настройки → Канал → Ключевые слова)
```
biography, biography documentary, life story, entire life, the entire life of, cutout lives, historical figures, famous people in history, history explained, animated history, animated biography, stick figure history, history in minutes, myths debunked, true story, world history, steve jobs, napoleon
```

## Настройки
- Страна: ваша. Язык видео по умолчанию: английский. Категория по умолчанию: Education.
- Аудитория по умолчанию: «Нет, не для детей».
- Раскрытие ИИ («Altered or synthetic content»): ДА на каждом ролике.
- Водяной знак (Брендинг → Водяной знак): можно поставить `avatar_800x800.jpg`, показывать «в конце видео».
- Ссылки: не нужны. Личные контакты не указываем.

## Плейлисты
1. **Full Biographies** (все длинные ролики)
2. **Tech & Inventors** (Steve Jobs и дальше)
3. **Emperors, Kings & Queens** (Napoleon и дальше)

## Первые ролики (пакеты в `<герой>/upload/`)
| # | Ролик | Длина | Статус |
|---|-------|-------|--------|
| 1 | The Entire Life of NAPOLEON (He Wasn't Short) — `napoleon2/upload/` | 6:56 | готов |
| 2 | The Entire Life of STEVE JOBS (The Garage Was a Myth) — `jobs/upload/` | 6:43 | финальный рендер в аппликации |

Порядок: первым Jobs, он ближе молодой американской аудитории. Через 3–4 дня Napoleon. Дальше по одному ролику в неделю.
Трейлер канала: пока не нужен. Когда будет 3+ ролика, на главной для неподписанных поставить самый просматриваемый.
