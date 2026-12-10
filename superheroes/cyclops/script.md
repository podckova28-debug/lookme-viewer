# Why It Sucks to Be Cyclops — пилот рубрики «Why It Sucks to Be…» (v2, 10.12.2026)

**Название ролика:** «Why It Sucks to Be Cyclops». Запасное — «Cyclops Is Just Superman's Demo Version».
**Длина:** ~7 мин (≈ 1 100 слов).
**Кадры:** ≈ 125, 2 кадра на реплику, смена каждые ~3 секунды. Это ≈ 28 кредитов.

## Тон (главное отличие от наших документальных каналов)
- Это не документалка, а **история неудачника, рассказанная другом**: сочувственно, с подколками, как в стендапе.
- Факты из комиксов и фильмов — только опора для житейских ситуаций, понятных каждому:
  - странный новенький в школе;
  - первое свидание;
  - тебя бросили ради «плохого парня»;
  - встречаешься с копией бывшей;
  - тебя слил даже Голливуд.
- Сквозные шутки:
  1. **«Демо-версия Супермена»**;
  2. **очки в помещении**;
  3. **Logan зовёт его «Slim»**;
  4. **красный и узкий мир**: красная полоска, как прорезь почтового ящика, и поэтому он зануда, который видит только план.
  Каждая возвращается в финале.
- Чистых «плоских» шуток-фактов — не больше четверти, остальное — эмоция и узнавание.
- Голос: тёплый, живой, с иронией, не дикторский. Паузы перед добивками.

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
- Сделать эталоны для остальных героев (по 1 кадру, потом референсом):
  - **Jean** — рыжая, зелёное платье или свитер;
  - **Professor** — лысый мужчина в костюме, в инвалидном кресле;
  - **Scott-подросток** — в солнечных очках.
- Имена — только в озвучке, названии и надписях на экране.

## Сценарий
Колонки: № реплики, текст для TTS, идеи кадров (по 1–3 на реплику).

### COLD OPEN
| # | Текст | Кадры |
|---|---|---|
| 1 | Every superhero comes with a starter pack. | Ряд коробок с ярлыками «starter pack», герои-силуэты разбирают |
| 2 | Superman got the deluxe edition. Flight, super strength, x-ray vision, ice breath, heat vision... and great hair. | Огромная золотая коробка «DELUXE», из неё сыплются способности; силуэт с идеальной причёской |
| 3 | Scott Summers got the demo version. | Scott держит крошечную коробочку «DEMO» |
| 4 | One feature. Eye beams. And a bug nobody ever fixed: they don't turn off. | Окно ошибки «Known issue: cannot turn off. Status: won't fix» |
| 5 | This is the story of a guy who did everything right... and still lost to a short, hairy Canadian. | Scott в костюме смотрит, как Logan уходит с его девушкой и мотоциклом |

### THE WEIRD KID
| # | Текст | Кадры |
|---|---|---|
| 6 | Scott's life starts with a plane on fire, a mom with one parachute for two kids, and a hard landing. Head first. | Горящий самолёт → мальчик в кустах вверх ногами |
| 7 | He wakes up an orphan with a brain injury. A few years later, his eyes start blowing up buildings. | Подросток в очках, за спиной дымящееся здание; он пожимает плечами |
| 8 | Picture high school. You're the new kid. And you wear sunglasses indoors. | Класс, все оборачиваются на мальчика в тёмных очках |
| 9 | Everyone thinks you're trying to look cool. | Девочки закатывают глаза, пометка «try-hard» |
| 10 | You're not. You're trying not to kill the lunch lady. | Столовая: буфетчица с половником, Scott вежливо смотрит в пол |
| 11 | You can't look anyone in the eye. Not in a shy way. In a legally dangerous way. | Scott смотрит в стену, за ним очередь людей; пометка «safe zone» |
| 11a | And the visor doesn't help. It's one thin red stripe. Scott sees the whole world through a mail slot. | Вид глазами Scott: мир через узкую красную щель, как через прорезь почтового ящика |
| 11b | Imagine watching a sunset, a football game and your crush... all through a letterbox. | Три мини-кадра через ту же щель: закат, мяч, девушка (видна только полоска) |

### DAILY LIFE (немного «плоских» шуток из v1)
| # | Текст | Кадры |
|---|---|---|
| D1 | And everyday life? Forget it. Everyone calls it a laser, but it's not even hot. It's pure force. His eyes basically punch things. | Из визора вылетает огромный кулак-луч |
| D2 | So he can't even make toast. He looks at the toast, and the toast goes through the wall. | Кадр `refs/hero_A_toast.png` / дыра в стене в форме тоста |
| D3 | At this point, wouldn't it be easier to just buy a laser cannon? One you can put down. One with a safety. One that doesn't follow you into the shower. | Scott у витрины с пушкой; потом Scott в душевой шапочке и визоре |
| D4 | A sneeze isn't a sneeze for Scott. It's a demolition. | Дом без второго этажа, Scott с салфеткой; пометка «bless you» |
| D5 | And the eye doctor? Absolutely not. | Окулист: «read the bottom line», вместо таблицы дыра |

### THE GOOD STUDENT
| # | Текст | Кадры |
|---|---|---|
| 12 | Then a bald man in a wheelchair shows up and says: "I know what you are. And I have a school for people like you." | Professor у двери приюта, протягивает руку |
| 13 | And for the first time in his life... someone actually wants him. | Scott в дверях особняка, тёплый свет, рюкзак за плечом |
| 14 | So Scott becomes the perfect student. Never late. Always does the reading. Irons his uniform. | Scott гладит форму, расписание на стене |
| 14a | Maybe that's why he's such a rules guy. When your whole world is one narrow red stripe, you stick to the plan. | Scott смотрит через щель только на листок «PLAN», вокруг вечеринка, которой он не видит |
| 15 | He's the kid who reminds the teacher she forgot to give homework. | Класс в ужасе смотрит на Scott с поднятой рукой |
| 16 | And then... he meets Jean. | Замедление: рыжая девушка входит в класс, вокруг сердечки |

### FIRST LOVE
| # | Текст | Кадры |
|---|---|---|
| 17 | Jean Grey. Smart, beautiful, and she can literally read his mind. | Jean улыбается; над головой Scott мысли «she's so pretty» видны всем |
| 18 | Which is great, because Scott is way too nervous to say anything out loud. | Scott красный как помидор, капля пота |
| 19 | Think about your first date. Candles, music, you lean in, you look deep into her eyes... | Свидание при свечах, романтический кадр |
| 20 | Scott can't do that. If Scott looks deep into her eyes, he blows a hole through her, and the restaurant behind her. | Тот же ресторан с дырой; официант с подносом замер |
| 21 | But somehow, it works. Years of slow dancing with his eyes shut. They become THE couple. | Медленный танец, Scott с закрытыми глазами, Jean ведёт |
| 22 | Scott has a plan. Marry Jean. Lead the team. And maybe one day, find out what colour her eyes really are. | Список «plan» в блокноте с сердечками |
| 23 | And then Logan walks in. | Дверь распахивается ногой, в проёме Logan с сигарой; музыка обрывается |

### THE OTHER GUY
| # | Текст | Кадры |
|---|---|---|
| 24 | Logan. Five foot three. Smells like a campfire and a brewery. Has claws, a motorcycle, and zero respect for rules. | Logan с банкой пива, вокруг пометки со стрелками: «claws», «5'3"», «smell» |
| 25 | He calls Scott "Slim". He borrows Scott's bike without asking. He's late to every meeting Scott planned. | Logan уезжает на мотоцикле Scott; Scott с планшетом у пустого стола |
| 26 | And Jean... starts looking at Logan the way she never quite looked at Scott. | Jean смотрит на Logan, Scott на заднем плане с букетом |
| 27 | Maybe because she can actually see Logan's eyes. | Крупно: глаза Logan / красный визор Scott |
| 28 | And here's the part that really hurts. Scott has the most dangerous stare on the planet. | Scott сверлит взглядом, визор светится |
| 29 | He could end this guy with a single look. | Logan пьёт кофе, на лбу красная точка прицела |
| 30 | And Logan is the one man on Earth it wouldn't work on. He just heals. | Logan после выстрела, дыра в майке затягивается; он не отрывается от газеты |
| 31 | The universe gave Scott exactly one weapon. And then sent him the only rival it can't hurt. | Scott смотрит в небо и грозит кулаком |
| 32 | In the movies, Jean kisses Logan. While still dating Scott. Twice. | Logan и Jean целуются, на стене две зарубки «1» «2» |
| 33 | Scott's out there saving the world, and his girlfriend is kissing a guy with sideburns like hedges. | Сплит: Scott держит падающий мост / поцелуй |

### MOVING ON (BADLY)
| # | Текст | Кадры |
|---|---|---|
| 34 | Then Jean dies. | Scott у надгробия под дождём, визор под зонтом |
| 35 | And Scott does what every heartbroken guy does. He finds someone new... who looks exactly like his ex. | Scott знакомится в баре с рыжей девушкой |
| 36 | Same red hair. Same face. Same everything. | Две фотографии рядом, одинаковые; пометка «spot the difference» |
| 37 | Everyone's dated someone who reminded them of their ex. Scott's actually was a copy. A clone, built by a supervillain, just to mess with him. | Злодей в тени хихикает за пробиркой |
| 38 | They have a baby. The baby gets sick with a techno-virus, and the only cure is two thousand years in the future. | Младенец с металлическими пятнами на руке, врач разводит руками |
| 39 | So Scott sends his son to the future. Most dads miss a soccer game. Scott missed the whole childhood. And the next twenty centuries. | Портал во времени, люлька уплывает; календарь «year 3990» |
| 40 | And then, of course... Jean comes back from the dead. | Jean стоит в дверях, Scott роняет кружку |
| 41 | Picture that dinner. Your ex who died. Your wife who's her clone. And you, in sunglasses, trying very hard not to make eye contact. | Неловкий ужин: две одинаковые рыжие напротив друг друга, Scott посередине |

### EVEN HOLLYWOOD
| # | Текст | Кадры |
|---|---|---|
| 42 | Even Hollywood picked a side. | Кинозвёзды на красной дорожке, Scott за ограждением |
| 43 | Wolverine got almost ten movies, a leather jacket, and Hugh Jackman's abs. | Logan на постере с десятью звёздами |
| 44 | Cyclops got killed off-screen, twenty minutes into the third film. | Кинозал, на экране пустое озеро, титр «20:00» |
| 45 | Off-screen. The man couldn't even get a death scene. He went out like an extra on a lunch break. | Scott в массовке с бейджем «EXTRA», ест сэндвич |

### ENDING
| # | Текст | Кадры |
|---|---|---|
| 46 | So let's recap. He got the demo version of Superman. | Коробка «DEMO» снова |
| 47 | He has never seen a sunset that wasn't red. Or wider than a mail slot. | Scott сидит на холме; красный закат виден узкой полоской |
| 48 | He lost the girl to a guy who calls him Slim. | Logan и Jean уезжают на его мотоцикле |
| 49 | And he can't even take off his glasses to wipe away the tears. | Слеза течёт из-под визора, Scott держит салфетку |
| 50 | But every morning, Scott still gets up, puts on the visor, and goes to save a world that likes Wolverine better. | Утро, Scott надевает визор у зеркала; за окном фанаты с плакатами Logan |
| 51 | So next time you see a guy wearing sunglasses indoors... be nice. He might be having a really hard life. | Человек в очках в кафе, ему улыбаются |
| 52 | Which hero do you think has it worse? Tell me in the comments. Next time: why it sucks to be Wolverine. He says he's fine. He's not. | Logan в аэропорту, рамка пищит — тизер |

## Факты под шутками (сверить перед озвучкой)
- Самолёт, один парашют на двух сыновей, парашют загорелся, удар головой.
- Травма мозга, из-за которой нельзя выключить силу.
- В детстве и юности — приют, потом его находит Профессор X; Scott — первый X-Man.
- Jean Grey — телепат.
- Logan: рост 5'3" в комиксах, зовёт Скотта «Slim». В фильме 2000 года уезжает на его мотоцикле.
- В фильмах Jean целует Logan: «Люди Икс 2» и «Последняя битва».
- Madelyne Pryor — клон Jean, создана Мистером Синистером. Их сын Nathan (Cable) заражён техноорганическим вирусом и отправлен на 2000 лет в будущее.
- Jean возвращается после смерти.
- Хью Джекман сыграл Россомаху почти в десяти фильмах, считая камео.
- В «Последней битве» (2006) Циклоп погибает за кадром в начале фильма.
