#!/bin/sh
# Собирает самодостаточные брифы: часть канала + общие правила. Запуск: sh handoff/src/build.sh
cd "$(dirname "$0")/.."
for p in "1_food:food" "2_people:people" "3_lifeas:lifeas" "4_diseases:diseases" "5_empires:empires" "6_objects:objects" "7_superheroes:superheroes" "8_people_new:people_new"; do
  out="CHAT_${p%%:*}.md"; cat "src/${p##*:}.md" src/common.md > "$out"; echo "$out $(wc -l < "$out") строк"
done
