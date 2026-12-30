# Нотатки до ПР №3 (NOTES-l3.md)

## Варіант
Група З-41, журнал №39, варіант 9 (39 mod 10 = 9), Шумко Андрій Сергійович.

## 1. stash list
```
stash@{0}: On lab3/variant-9-shumko: чернетка версії v9
```
Використано `git stash push -u -m "чернетка версії v9"`, щоб тимчасово сховати також новий невідстежуваний файл `draft-v9.txt`. Після `git stash pop` запис зник зі стека, а файл закомічено в гілку.

## 2. cherry-pick
Хеш на `feature/pick-9`: `409fe22` → хеш після `git cherry-pick` на `lab3/variant-9-shumko`: `7e2b63a`.
Хеші відрізняються, оскільки `cherry-pick` створює новий коміт-копію патча з новим батьківським комітом і часом створення.

## 3. reflog
```
d501ffe HEAD@{0}: commit (amend): Уточнити версію документа, варіант 9
7e2b63a HEAD@{1}: cherry-pick: Підняти версію документа
0163845 HEAD@{2}: checkout: moving from feature/pick-9 to lab3/variant-9-shumko
409fe22 HEAD@{3}: commit: Підняти версію документа
0163845 HEAD@{4}: checkout: moving from lab3/variant-9-shumko to feature/pick-9
```
У `reflog` збереглися обидва стани (до та після `git commit --amend`), оскільки `amend` локально переписав останній коміт до відправки на `origin`.

## 4. revert
```
abaae76 Revert "Зіпсувати рядок"
74a80f0 Зіпсувати рядок
d501ffe Уточнити версію документа, варіант 9
0163845 Відновити draft-v9.txt після stash pop
aff0101 Додати VERSION.md для lab3
```
Обидва коміти (`Зіпсувати рядок` та `Revert "Зіпсувати рядок"`) залишилися в історії, а рядок `ВЕРСІЯ: 0.0-зламано` прибрано з актуального стану файлу без переписування публічної історії.

## 5. тег
```
tag v0.1-shumko
Tagger: Andrii Shumko <andrii@feedo.ink>
Date:   Wed Dec 30 03:43:08 2026 +0100

Перший зріз варіанта 9

commit abaae768c16a46b6624c08e7bee5fb82ce755d28
Author: Andrii Shumko <andrii@feedo.ink>
Date:   Wed Dec 30 03:43:06 2026 +0100

    Revert "Зіпсувати рядок"
    
    This reverts commit 74a80f05d773548a01efcb6172b14bf43360b83e.
```
Створено анотований тег `v0.1-shumko` (`git tag -a`) і відправлено на `origin`.

## 6. rebase -i
Два проміжні коміти (`WIP: чернетка` і `fix typo`) об'єднано за схемою `pick` + `squash` у єдиний коміт `"Підняти версію документа"`, після чого виконано `git push --force-with-lease origin lab3/variant-9-shumko`.

## 7. blame
```
aff01019 (Andrii Shumko 2026-12-30 03:43:02 +0100 1) Версія документа: 0.1-init
01638459 (Andrii Shumko 2026-12-30 03:43:03 +0100 2) Проміжна правка перед stash
d501ffe1 (Andrii Shumko 2026-12-30 03:43:03 +0100 3) Версія документа: 0.3-lab3-v9
d501ffe1 (Andrii Shumko 2026-12-30 03:43:03 +0100 4) Уточнення варіанта 9
13bdc870 (Andrii Shumko 2026-12-30 03:43:11 +0100 5) WIP рядок для перевірки
```

## 8. fork
У моделі fork `origin` — це власний віддалений репозиторій студента на GitHub, а `upstream` — оригінальний репозиторій команди. Зміни забирають через `git fetch upstream`, свою гілку відправляють через `git push origin`, а пропозицію злиття відкривають через Pull Request у `upstream/main`.
