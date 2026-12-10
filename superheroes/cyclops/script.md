# Why It Sucks to Be Cyclops — пилот рубрики «Why It Sucks to Be…» (v4, 10.12.2026)

**Название ролика:** «Why It Sucks to Be Cyclops». Запасное — «Cyclops Is Just Superman's Demo Version».
**Длина:** ~6,5 мин (≈ 1 050 слов).
**Кадры:** ≈ 120, 2 кадра на реплику, смена каждые ~3 секунды. Это ≈ 30 кредитов.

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
- Голос: живой, насмешливый, как друг, который подкалывает. Паузы перед добивками.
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

## Сценарий
Колонки: № реплики, текст для TTS, идеи кадров (по 1–3 на реплику). Перед каждой причиной на экране — номер и название.

### COLD OPEN
| # | Текст | Кадры |
|---|---|---|
| 1 | This man has the most dangerous eyes on the planet. And he can't make toast. | Кадр с тостом (`refs/hero_A_toast.png`) |
| 2 | Cyclops. Leader of the X-Men. The guy in the red visor who shoots beams out of his face. | Scott в полный рост, стрелки: «visor», «leader», «face beams» |
| 3 | Today we find out why being him sucks. And, honestly, why some of it is his own fault. | Scott поправляет визор, пометка «his own fault» со стрелкой |

### #1 HE'S THE DEMO VERSION
| # | Текст | Кадры |
|---|---|---|
| 4 | Every superhero comes with a starter pack. | Ряд коробок «starter pack», герои-силуэты разбирают |
| 5 | Superman got the deluxe edition. Flight, super strength, x-ray vision, ice breath, heat vision... and great hair. | Огромная золотая коробка «DELUXE», силуэт с идеальной причёской |
| 6 | Cyclops got the demo version. One feature. Eye beams. | Scott держит крошечную коробочку «DEMO» |
| 7 | And they're not even good eye beams. Everyone calls them lasers. They're not. They're not hot. They're pure force. His eyes basically... punch. | Из визора вылетает огромный кулак-луч |
| 8 | Superman's heat vision can weld steel. Cyclops can push a shopping cart. | Сплит: силуэт сваривает балку / Scott взглядом толкает тележку из супермаркета |
| 9 | He looks at the toast, and the toast goes through the wall. | Дыра в стене в форме тоста, сосед заглядывает с той стороны |
| 10 | At this point, wouldn't it be easier to just buy a laser cannon? One you can put down. One with a safety. One that doesn't follow you into the shower. | Scott у витрины с пушкой; Scott в душевой шапочке и визоре, пушка спокойно лежит на полке |

### #2 THERE'S NO OFF BUTTON
| # | Текст | Кадры |
|---|---|---|
| 11 | And here's the bug. The beams don't turn off. Ever. | Окно ошибки «Known issue: cannot turn off. Status: won't fix» |
| 12 | As a kid, Scott jumped out of a burning plane with a parachute that was also on fire... and landed on his head. | Горящий самолёт и горящий парашют → мальчик в кустах вверх ногами |
| 13 | So the part of his brain that controls the beams? Gone. It's just ON. Forever. | Рентген мозга, участок «this part. gone.»; выключатель приклеен скотчем в положении ON |
| 14 | The only thing between Scott and a collapsing building is a pair of red glasses. | Scott держит очки двумя руками над рушащимся зданием |
| 15 | He showers in them. He sleeps in them. He got married in them. | Кадр `refs/hero_A_bed.png`; свадьба: невеста в фате, жених в визоре, священник нервничает |
| 16 | For Scott, a sneeze isn't a sneeze. It's a demolition. | Дом без второго этажа, Scott с салфеткой; пометка «bless you» |
| 17 | And the eye doctor? "Read the bottom line." There is no bottom line anymore. There is no wall anymore. | Окулист указкой на дыру, где была таблица |

### #3 HE SEES THE WORLD THROUGH A MAIL SLOT
| # | Текст | Кадры |
|---|---|---|
| 18 | And those glasses are one thin red stripe. Scott sees the entire world through a mail slot. | Вид глазами Scott: мир через узкую красную щель |
| 19 | Sunsets, football, his crush... all through a letterbox. All in red. | Три мини-кадра через щель: закат, мяч, девушка (только полоска) |
| 20 | He hasn't seen the colour green since puberty. Somewhere, a tree is offended. | Дерево с обиженным лицом |
| 21 | And honestly, it explains his personality. When your whole world is one narrow red stripe... you get a little narrow-minded. | Scott смотрит через щель только на листок «PLAN», вокруг вечеринка, которой он не видит |
| 22 | Scott is the guy who reminds the teacher she forgot to give homework. He irons his superhero suit. He has a laminated schedule for saving the world. | Класс в ужасе смотрит на Scott с поднятой рукой; Scott гладит костюм; ламинированное расписание |
| 23 | Everyone else on the team is fun. Scott says: "Okay, team. Quick meeting about the meeting." | Команда зевает, Scott у доски «MEETING ABOUT THE MEETING» |

### #4 DATING HIM IS A CRIME SCENE
| # | Текст | Кадры |
|---|---|---|
| 24 | Now imagine dating him. | Scott с букетом у двери, поправляет визор |
| 25 | Candles. Music. She leans in, he looks deep into her eyes... and blows a hole through her and the restaurant behind her. | Свидание при свечах → тот же ресторан с дырой, официант с подносом замер |
| 26 | For Scott, eye contact isn't romantic. It's attempted murder. | Лента «CRIME SCENE» у ресторана |
| 27 | Somehow, he still got the girl. Jean Grey. Smart, beautiful, telepathic. | Jean улыбается, рыжие волосы, зелёный свитер |
| 28 | Which is perfect, because Scott is way too awkward to say anything out loud. She just reads it. | Над головой Scott мысли «she's so pretty», видные всем; Scott красный как помидор |
| 29 | They've been together for years, and he still doesn't know what colour her eyes are. | Jean через красную щель — глаза просто красные; пометка «??» |

### #5 THE OTHER GUY
| # | Текст | Кадры |
|---|---|---|
| 30 | And then Logan walks in. | Дверь распахивается ногой, в проёме Logan с сигарой |
| 31 | Five foot three. Smells like a campfire and a brewery. Claws, a leather jacket, and zero rules. | Logan с банкой пива, стрелки: «claws», «5'3"», «smell» |
| 32 | He calls Scott "Slim". He borrows Scott's motorcycle without asking. He skips every meeting Scott planned. Including the meeting about the meeting. | Logan уезжает на мотоцикле Scott; Scott один у доски |
| 33 | And Jean starts looking at Logan the way she never looked at Scott. Maybe because she can actually see Logan's eyes. | Jean смотрит на Logan, Scott сзади с букетом; крупно: глаза Logan / визор Scott |
| 34 | Here's what really hurts. Scott has the most dangerous stare on the planet. He could end this guy with one look. | Logan пьёт кофе, на лбу красная точка прицела |
| 35 | And Logan is the one man on Earth it doesn't work on. He just heals. And keeps reading the newspaper. | Дыра в газете и майке затягивается, Logan не отрывается от чтения |
| 36 | In the movies, Jean kisses Logan. Twice. The first time, she was still dating Scott. The second time, Scott was already dead. So... progress? | Поцелуй, на стене две зарубки «1» «2»; пометка «progress?» |
| 37 | Scott is out there holding up a collapsing bridge, and his girlfriend is kissing a guy with sideburns like hedges. | Сплит: Scott держит мост / поцелуй |

### #6 HIS LOVE LIFE IS A SOAP OPERA (AND HE'S NOT INNOCENT)
| # | Текст | Кадры |
|---|---|---|
| 38 | Then Jean dies. And Scott does what every heartbroken guy does. He finds someone who looks exactly like his ex. | Надгробие → бар, Scott знакомится с рыжей девушкой |
| 39 | Same red hair. Same face. Because she was literally a clone. Made by a supervillain. Just to mess with him. Yes, that's a thing. | Две одинаковые фотографии «spot the difference»; злодей в тени хихикает за пробиркой |
| 40 | They have a baby. The baby catches a robot virus. Also a thing. So Scott sends his son two thousand years into the future. | Портал во времени, люлька уплывает |
| 41 | Most dads miss a soccer game. Scott missed two millennia. | Календарь «year 3990», Scott у пустого футбольного поля |
| 42 | Then Jean comes back from the dead... and Scott leaves his clone-wife to go back to her. Not great, Scott. | Scott на цыпочках уходит с чемоданом; пометка «not great, Scott» |
| 43 | And later, while married to Jean, he has an affair. In his head. With another telepath. | Scott на диване с закрытыми глазами, облачко мыслей с блондинкой в белом |
| 44 | That's the most Scott way to cheat. No touching. All thinking. Probably on a schedule. | Пометка «no touching. all thinking.» и ламинированное расписание «affair: Tue 3pm» |
| 45 | And cheating on a telepath is like robbing a bank when the security guard lives inside your head. | Jean за спиной Scott скрестила руки; лампочка «BUSTED» |

### #7 EVEN HOLLYWOOD PICKED LOGAN
| # | Текст | Кадры |
|---|---|---|
| 46 | Wolverine got almost ten movies, a leather jacket, and Hugh Jackman's abs. | Logan на постере с десятью звёздами |
| 47 | Cyclops got killed off-screen, twenty minutes into the third film. | Кинозал, на экране пустое озеро, титр «20:00» |
| 48 | Off-screen. The man didn't even get a death scene. He went out like an extra on a lunch break. | Scott в массовке с бейджем «EXTRA», ест сэндвич |

### ENDING
| # | Текст | Кадры |
|---|---|---|
| 49 | So let's recap. He's the demo version of Superman. A laser cannon would be an upgrade. | Коробка «DEMO»; рядом пушка с бантиком «upgrade» |
| 50 | He sees the world through a red mail slot. He can't make toast. He can't sneeze. He can't make eye contact. | Быстрый монтаж: щель, тост, чих, ресторан |
| 51 | And he lost the girl to a guy who calls him Slim. | Logan и Jean уезжают на его мотоцикле |
| 52 | To be fair, years later, the internet took his side. "Cyclops was right" became a meme. They even printed it on T-shirts. | Футболки «CYCLOPS WAS RIGHT» на вешалке |
| 53 | He still can't tell what colour they are. | Те же футболки через красную щель — все одного красного цвета |
| 54 | Which hero should we roast next? Tell me in the comments. Next time: why it sucks to be Wolverine. He says he's fine. He's not. | Logan в аэропорту, рамка пищит — тизер |

## Факты под шутками (сверить перед озвучкой)
- Самолёт и горящий парашют, удар головой. Травма мозга, из-за которой нельзя выключить силу.
- Лучи — концентрированная сила, а не жар. Защищает рубиновый кварц.
- Jean Grey — телепат.
- Logan: рост 5'3" в комиксах, зовёт Скотта «Slim». В фильме 2000 года уезжает на его мотоцикле.
- В фильмах Jean целует Logan: «Люди Икс 2» (Scott жив) и «Последняя битва» (Scott уже погиб).
- Madelyne Pryor — клон Jean, создана Мистером Синистером. Их сын Nathan (Cable) заражён техноорганическим вирусом и отправлен на 2000 лет в будущее.
- Jean возвращается; Scott уходит от Madelyne к Jean.
- Психическая измена с Emma Frost при живой жене Jean (комиксы New X-Men).
- Хью Джекман сыграл Россомаху почти в десяти фильмах, считая камео.
- В «Последней битве» (2006) Циклоп погибает за кадром в начале фильма.
- «Cyclops was right» — мем фанатов, есть официальные футболки.
