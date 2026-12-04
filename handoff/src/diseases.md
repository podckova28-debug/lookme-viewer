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
