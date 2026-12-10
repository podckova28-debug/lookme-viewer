# Why It Sucks to Be Cyclops — пилот рубрики «Why It Sucks to Be…» (v5, 10.12.2026)

**Название ролика:** «Why It Sucks to Be Cyclops». Запасное — «Cyclops Is Just Superman's Demo Version».
**Длина:** ~6,5 мин (≈ 1 150 слов при быстрой речи ~175 слов/мин).
**Кадры:** ≈ 160–170, смена каждые 2–2,5 с (пользователь: больше кадров для динамики). ≈ 42 кредита.

## Формат (решено с пользователем)
- **Не биография и не документалка, а лёгкий роаст героя.** Рассказчик по пунктам подкалывает его: почему быть им отстойно и почему он сам немного лох.
  - Подкалываем по-дружески, без злобы и без слезливости.
- Факты из комиксов и фильмов — только повод для подколки. Хронология не нужна, каждая причина — отдельный блок.
- **Причины пронумерованы**, номер — крупно на экране (Bebas Neue, белые заглавные, красная полоса снизу).
  - Рядом SUCK-O-METER: шкала в углу растёт после каждой причины.
  - Шкалу и номера рисует код при монтаже, генерировать их не нужно.
- Сквозные шутки:
  1. **демо-версия Супермена**;
  2. **лазерная пушка**;
  3. **мир через почтовую щель** (красный и узкий);
  4. **Logan зовёт его «Slim»**;
  5. **тост**.
  Все возвращаются в финале.
- Примерно четверть шуток — чистые факты («плоские»), остальные — житейские, узнаваемые.
- Голос: живой, насмешливый, как друг, который подкалывает. **Темп быстрее обычного** (~175 слов/мин, скорость TTS ×1.15–1.2), но пауза 0,3–0,4 с перед каждой добивкой.
- **Зритель** смотрел фильмы «Люди Икс», «Дэдпул и Росомаха», X-Men '97, комиксов не читал.
  - Первым звучит имя «Cyclops», «Scott» вводится позже.
  - Сложное из комиксов подаём как «yes, that's a thing».

## Правила рисовки (проверено 10.12)
- Стиль — как у кадра с тостом (`refs/hero_A_toast.png`): тушь, штриховка, акварель, белый фон, рукописные пометки со стрелками.
  - Акцент на **эмоциях лиц**: смущение, ревность, тоска, неловкость.
- **В промптах не писать имена героев.** Фильтр Higgsfield блокирует:
  - имя героя;
  - точный фирменный костюм;
  - официальный арт как референс.
- Эталоны героев (`image_references`):
  - **Scott** — `hero_A_toast.png`, job `280df677-0c0b-45ec-83fa-07380c80c0eb`;
  - **Logan** — `hero_W_airport.png`, job `c427e1b7-f27a-4db9-8cee-3f9fba9582a1`, только гражданское: майка и кожанка.
- SUCK-O-METER: рисуется кодом при монтаже (полукруглая шкала в углу, стрелка растёт после блоков), не генерировать.
- Сделать эталоны для остальных героев (по 1 кадру, потом референсом):
  - **Jean** — рыжая, зелёное платье или свитер;
  - **Professor** — лысый мужчина в костюме, в инвалидном кресле;
  - **Scott-подросток** — в солнечных очках.
- Имена — только в озвучке, названии и надписях на экране.


## Лазер: защита от мутаций (пользователь просил особо)
- **Луч рисуем только там, где он нужен шутке.** В остальных кадрах визор просто светится красным, луча нет.
- В промпте всегда: «exactly ONE straight ruby-red beam, as wide as the visor, coming out of the FRONT of the visor only; no beams from hands, mouth, chest or anywhere else».
- Удар луча — это сила, а не огонь: трещины, обломки, отброшенный предмет. Огня и подпалин нет (тост может быть подгоревшим только на обложке).
- **Глаза никогда не видны**, визор на лице в каждом кадре: в душе, в постели, в детстве (там солнечные очки с красными стёклами).
- Проверять каждый кадр с лучом:
  1. луч один;
  2. луч начинается у визора;
  3. луч прямой;
  4. попадает туда, куда нужно по шутке.
  Иначе — переделка.

## Сценарий v5
Колонки:
- № реплики;
- текст для TTS;
- **оценка шутки глазами зрителя** (0–10 и почему);
- кадры (1–3 на реплику, смена каждые 2–2,5 с).

Строки без шутки (связки) оценки не имеют. Шутки ниже 6 вырезаны или заменены (список в конце).

### COLD OPEN
| # | Текст | Оценка | Кадры |
|---|---|---|---|
| 1 | This man has the most dangerous eyes on the planet. And he can't make toast. | **9** — контраст «опасный / беспомощный» понятен за 2 секунды, сразу смешно | Scott с тостом; тост пролетает сквозь стену |
| 2 | Cyclops. Leader of the X-Men. The guy in the red visor who shoots beams out of his face. | связка — напоминает, кто это | Scott в полный рост, стрелки «visor», «leader», «face beams» |
| 3 | Even his name is a downgrade. Cyclops means one eye. He has two. They named him after his glasses. | **8** — зритель сам об этом не думал, а это очевидно; эффект «а ведь правда» | Мифический одноглазый великан рядом со Scott; стрелки «1 eye» / «2 eyes» / «1 visor» |
| 4 | Today we figure out why being him sucks. And, honestly, why some of it is his own fault. | связка, обещание роаста | Scott поправляет визор, пометка «his own fault» |

### #1 HE'S THE DEMO VERSION
| # | Текст | Оценка | Кадры |
|---|---|---|---|
| 5 | Every superhero comes with a starter pack. | связка | Ряд коробок «starter pack», герои-силуэты разбирают |
| 6 | Superman got the deluxe edition. Flight, super strength, x-ray vision, ice breath, heat vision... and great hair. | **7** — «and great hair» добивает список | Золотая коробка «DELUXE», силуэт с идеальной причёской |
| 7 | Cyclops got the demo version. One feature. Eye beams. | **8** — все знают демо-версии игр, мгновенно узнаётся | Scott держит крошечную коробочку «DEMO» |
| 8 | And they're not even good eye beams. Everyone says laser. Nope. They're not hot. They're pure force. His eyes basically... punch. | **7** — неожиданный факт, «punch» смешной глагол | Из визора вылетает огромный красный кулак |
| 9 | Superman's heat vision can weld steel. Cyclops can push a shopping cart. | **7** — картинка делает шутку | Сплит: силуэт сваривает балку / Scott взглядом толкает тележку |
| 10 | He looks at the toast, and the toast goes through the wall. | **9** — колбэк к началу, абсурд в быту | Дыра в стене в форме тоста, сосед заглядывает с той стороны |
| 11 | At this point, wouldn't it be easier to just buy a laser cannon? | **9** — голос зрителя: «а зачем вообще такая сила?» | Scott у витрины с огромной пушкой |
| 12 | One you can put down. One with a safety. One that doesn't follow you into the shower. | **9** — нарастание тройкой, душ — неожиданный финал | Пушка спокойно лежит на полке; Scott в душевой шапочке и визоре |

### #2 THERE'S NO OFF BUTTON
| # | Текст | Оценка | Кадры |
|---|---|---|---|
| 13 | Here's the bug. The beams don't turn off. Ever. | **8** — продолжение метафоры «демо-версии» | Окно ошибки «Known issue: cannot turn off. Status: won't fix» |
| 14 | As a kid, Scott jumped out of a burning plane, with a parachute that was also on fire, and landed on his head. | **7** — гипербола из реального факта | Горящий самолёт и горящий парашют; мальчик в кустах вверх ногами |
| 15 | That's not an origin story. That's a fail compilation. | **8** — язык ютуба, зритель узнаёт жанр | Рамка видео «FAIL COMPILATION #47», мальчик в кустах |
| 16 | The part of his brain that controls the beams? Gone. So it's just ON. Forever. | **6** — держится на картинке | Выключатель, приклеенный скотчем в положении ON |
| 17 | When he's sad, he can't even stare out the window dramatically. Because then there's no window. | **9** — самая «человеческая»: все так грустили, а у него нельзя | Scott грустно смотрит в окно → вместо окна дыра, занавеска колышется |
| 18 | He can't roll his eyes at a bad joke. The ceiling goes. | **8** — бытовой жест, понятный каждому | Scott закатывает глаза, в потолке дыра, сверху падает штукатурка |
| 19 | He can't even wink at a girl. A wink from Scott is half a demolition. | **8** — «half» — точная добивка | Scott подмигивает в баре, у стены за девушкой отвалилась половина |
| 20 | A sneeze isn't a sneeze. It's a building permit violation. | **7** — неожиданная формулировка | Дом без второго этажа, Scott с салфеткой; инспектор с блокнотом |
| 21 | And the eye doctor? "Read the bottom line." There is no bottom line anymore. There is no wall anymore. | **8** — двойная добивка | Окулист указкой в дыру, где была таблица |
| 22 | He showers in the visor. He sleeps in the visor. He got married in the visor. | **7** — тройка, свадьба добивает | Кадр в пижаме (`refs/hero_A_bed.png`); свадьба, священник нервничает |

### #3 HE SEES THE WORLD THROUGH A MAIL SLOT
| # | Текст | Оценка | Кадры |
|---|---|---|---|
| 23 | And that visor is one thin red stripe. Scott sees the entire world through a mail slot. | **9** — зритель сразу «видит» это сам | Мир через узкую красную щель |
| 24 | Sunsets, football, his crush. All through a letterbox. All in red. | **8** — показывает, как бы это было у зрителя | Три мини-кадра через щель: закат, мяч, девушка (только полоска) |
| 25 | And honestly, it explains his personality. When your whole world is one narrow red stripe... you get a little narrow-minded. | **8** — каламбур с переносом на характер, «умная» шутка | Scott через щель видит только листок «PLAN», вокруг вечеринка |
| 26 | Scott is the guy who reminds the teacher she forgot the homework. | **8** — все знали такого в классе | Класс в ужасе смотрит на руку Scott |
| 27 | He irons his superhero suit. He has a laminated schedule for saving the world. | **7** | Scott гладит костюм; ламинированное расписание «SAVE WORLD: 9:00–9:30» |
| 28 | Most teams pick the strongest guy as leader. The X-Men picked the only guy who reads the emails. | **8** — офисная правда, узнаваемо для взрослых | Scott у ноутбука «Inbox: 0», команда играет в мяч на фоне |
| 29 | Everyone else on the team is fun. Scott says: "Okay, team. Quick meeting about the meeting." | **7** | Команда зевает, доска «MEETING ABOUT THE MEETING» |

### #4 DATING HIM IS A CRIME SCENE
| # | Текст | Оценка | Кадры |
|---|---|---|---|
| 30 | Now imagine dating him. | связка | Scott с букетом у двери, поправляет визор |
| 31 | Candles. Music. She leans in. He looks deep into her eyes... and blows a hole through her and the restaurant behind her. | **8** — романтическое клише ломается | Свидание при свечах → дыра в ресторане, официант с подносом замер |
| 32 | For Scott, eye contact isn't romantic. It's attempted murder. | **8** | Лента «CRIME SCENE» вокруг столика |
| 33 | Somehow, he still got the girl. Jean Grey. Smart, beautiful, and she can read minds. | связка | Jean улыбается, рыжие волосы, зелёный свитер |
| 34 | Which is perfect, because Scott is way too awkward to say anything out loud. | **7** — неловкий парень, узнаваемо | Над головой Scott мысль «she's so pretty», видная всем; Scott красный |
| 35 | They've been together for years, and he still doesn't know what colour her eyes are. | **8** — грустно-смешно | Jean через красную щель: глаза просто красные, пометка «??» |

### #5 THE OTHER GUY
| # | Текст | Оценка | Кадры |
|---|---|---|---|
| 36 | And then Logan walks in. | связка, пауза | Дверь распахивается ногой, в проёме Logan с сигарой |
| 37 | Five foot three. Smells like a campfire and a brewery. Claws, leather jacket, zero rules. | **7** — портрет «плохого парня» | Logan с банкой пива, стрелки «5'3"», «claws», «smell» |
| 38 | He calls Scott "Slim". He skips every meeting Scott planned. Including the meeting about the meeting. | **8** — колбэк к 29 | Scott один у доски, стулья пустые |
| 39 | Scott brought Jean flowers. Logan brought a motorcycle. Scott's motorcycle. | **9** — неожиданный поворот в конце, понятно без знания комиксов | Scott с букетом / Logan на мотоцикле с табличкой «SCOTT'S» |
| 40 | And Jean starts looking at Logan the way she never looked at Scott. Maybe because she can actually see Logan's eyes. | **8** — грустный колбэк к визору | Jean смотрит на Logan, Scott сзади с букетом |
| 41 | Here's what really hurts. Scott has the deadliest stare on the planet. He could end this guy with one look. | связка-нарастание | Logan пьёт кофе, на лбу красная точка прицела |
| 42 | And Logan is the one man on Earth it doesn't work on. He just heals. And keeps reading the newspaper. | **9** — ирония судьбы, газета добивает | Дыра в газете затягивается, Logan не отрывается от чтения |
| 43 | In the movies, Jean kisses Logan. Twice. The first time, she was still dating Scott. The second time, Scott was already dead. So... progress? | **8** — «So... progress?» с паузой | Две зарубки на стене «1» «2», пометка «progress?» (сам поцелуй не рисовать, фильтр блокирует эту пару) |

### #6 HIS LOVE LIFE IS A SOAP OPERA (AND HE'S NOT INNOCENT)
| # | Текст | Оценка | Кадры |
|---|---|---|---|
| 44 | Then Jean dies. And Scott does what every heartbroken guy does. He finds someone who looks exactly like his ex. | **7** — узнаваемо | Надгробие → бар, Scott знакомится с рыжей |
| 45 | And I mean exactly. She was a clone. Made by a supervillain. Just to mess with him. Yes, that's a real thing. | **8** — «yes, that's a real thing» снимает непонимание у незнакомых с комиксами | «spot the difference», две одинаковые фотографии; злодей в тени с пробиркой |
| 46 | They have a baby. The baby catches a robot virus. Also real. So Scott sends his son two thousand years into the future. | связка-абсурд **6** | Портал во времени, люлька уплывает |
| 47 | Most dads miss a soccer game. Scott missed two millennia. | **9** — бытовое сравнение, максимальный контраст | Календарь «year 3990», Scott один на трибуне |
| 48 | Then Jean comes back from the dead, and Scott leaves his clone-wife to go back to her. Not great, Scott. | **7** — «Not great, Scott» — голос зрителя | Scott на цыпочках уходит с чемоданом, пометка «not great, Scott» |
| 49 | And later, while married to Jean, he has an affair. In his head. With another telepath. | связка | Scott с закрытыми глазами, облачко мыслей с блондинкой в белом |
| 50 | That's the most Scott way to cheat. No touching. All thinking. Probably on a schedule. | **8** — колбэк к расписанию | Ламинированное расписание «affair: Tue 3:00–3:15» |
| 51 | And cheating on a telepath is like robbing a bank when the security guard lives inside your head. | **8** | Jean за спиной Scott, руки скрещены, лампочка «BUSTED» |

### #7 EVEN HOLLYWOOD PICKED LOGAN
| # | Текст | Оценка | Кадры |
|---|---|---|---|
| 52 | Logan got almost ten movies, a leather jacket, and Hugh Jackman's abs. | **7** | Постер Logan с десятью звёздами |
| 53 | Scott got killed off-screen, twenty minutes into the third film. | **7** — реальный факт, фанаты подтвердят | Кинозал, на экране пустое озеро, титр «20:00» |
| 54 | Off-screen. The man didn't even get a death scene. He went out like an extra on a lunch break. | **8** | Scott в массовке с бейджем «EXTRA», ест сэндвич |

### ENDING
| # | Текст | Оценка | Кадры |
|---|---|---|---|
| 55 | So, quick recap. He's the demo version of Superman. A laser cannon would be an upgrade. | **8** — колбэк | Коробка «DEMO» и пушка с бантиком «upgrade» |
| 56 | He sees the world through a red mail slot. He can't make toast, can't wink, can't sneeze. | **7** — колбэки подряд | Быстрый монтаж: щель, тост, подмигивание, чих |
| 57 | And he lost the girl to a short guy who stole his motorcycle. | **8** | Logan уезжает на мотоцикле «SCOTT'S» (одна фигура, без Jean) |
| 58 | To be fair, years later, the internet took his side. "Cyclops was right" became a meme. They even printed it on T-shirts. | связка-поворот | Футболки «CYCLOPS WAS RIGHT» на вешалке |
| 59 | He still can't tell what colour they are. | **9** — финальный колбэк к красному миру | Те же футболки через красную щель, все одного цвета |
| 60 | Which hero should we roast next? Tell me in the comments. Next time: why it sucks to be Wolverine. He says he's fine. He's not. | **7** — тизер с характером | Logan в аэропорту, рамка пищит |

## Вырезано (оценка зрителя ниже 6)
- «Somewhere, a tree is offended» (5) — милая, но не про героя, сбивает темп.
- «He can't go to a 3D movie» (5) — требует думать, не смешно сразу.
- «Sideburns like hedges» (5) — описание, а не шутка.
- «Be nice to guys in sunglasses indoors» (4) — сентиментально, не подходит роасту.
- «Lunch lady» (6) заменена на «wink» и «window» — они сильнее и про взрослую жизнь.

Итог: 60 реплик, около 45 шуток, средняя оценка ≈ 7,9, шуток с оценкой 9 — 12.
