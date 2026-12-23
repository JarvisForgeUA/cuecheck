# CueCheck Studio 2.0 | Offline SRT subtitle checker for Windows

**Would you catch a $15 price translated as $50?** Open the demo and compare the original with the German track at 00:02. Correct the price in the editor and watch the review count change. Check the missing percent sign separately.

[Watch the 16-second illustration](CueCheck.mp4) · [Windows x64 beta](CueCheck-2.0-beta.6-Windows.zip) · [Source and tests](CueCheck-2.0-beta.6-source.zip)

Extract the Windows ZIP, read START.txt and run CueCheck.exe. Keep the console open. The browser connects to a local server. No Python needed. One distinct video per day, repeat opens allowed. SRT checks are free. Sales are closed. Unsigned preview, tested in Linux Chromium only. Optional local speech and translation models require separate downloads and are still experimental. Always review results.

## Українська
Розпакуйте архів для Windows, відкрийте CueCheck.exe та виберіть приклад. Зіставте ціни в оригіналі й перекладі на другій секунді. Виправте суму й перевірте знак відсотка. Одне відео на день безкоштовно.

## Русский
Распакуйте архив для Windows и откройте CueCheck.exe. Нажмите «Пример». На второй секунде в немецком переводе замените $50 на $15 и проверьте, какие замечания остались. Одно видео в день бесплатно.

## Deutsch
Entpacke das Windows-Archiv, öffne CueCheck.exe und starte das Beispiel. Vergleiche die Beträge bei Sekunde zwei und korrigiere den deutschen Preis. Ein Video pro Tag ist kostenlos.

## Español
Descomprime el archivo para Windows y abre CueCheck.exe. En el ejemplo, compara los precios en el segundo dos y corrige la traducción alemana. Un vídeo gratis al día.

## Français
Décompressez le fichier Windows et ouvrez CueCheck.exe. Dans l’exemple, comparez les prix à la deuxième seconde et corrigez la traduction allemande. Une vidéo gratuite par jour.

## Português
Extraia o arquivo para Windows e abra CueCheck.exe. No exemplo, compare os preços no segundo dois e corrija a tradução em alemão. Um vídeo gratuito por dia.

## Checks inherited from beta 4

- Reference prompt when you open more than one SRT. If the timestamps do not match reliably, check the highlighted cues manually.
- Review signs, number order, split and merged lines, currency markers and promo codes. The checks can miss context or flag harmless differences.
- Browse 150 findings per page. Undo the last batch fix after adding another file.
- Use **Summary without filenames or text** for a JSON count by file number and issue type. The normal ZIP contains actual subtitles. Do not share it with anyone who should not see your work.
- SRT imports must be UTF-8. Limit 2 MB and 60,000 lines per file, 30 files and 10 MB in total.
- The downloadable HTML is the SRT-only version. Open it in a local browser. Video and optional speech tools require the desktop build.

## Save your work
Save project downloads a private JSON file with both versions of the captions, filenames, settings, terms and track selection. Open project restores them. Video, keys, undo history and AI responses are excluded. Reattach video separately.

The desktop build can review a selected pair in 20-second sections with local Ollama and qwen2.5:3b. Review the skipped count and processed total. Export before you change tracks. The review includes text. This experimental feature has been tested with simulated responses, not validated for translation accuracy.


CueCheck Studio 2.0 • Бета 6 для Windows x64

1. Распакуйте весь ZIP. Запустите CueCheck.exe. Оставьте окно службы открытым.
   Браузер подключится к локальной странице. Для базовой проверки можно
   открыть CueCheck-Offline.html отдельно. Python не требуется.
   Сборка без цифровой подписи. Сравните SHA-256 с опубликованной суммой.

2. Нажмите «Попробовать пример». В немецкой версии на второй секунде
   исправьте $50 на $15. Проверьте отдельно SALE20 и отсутствие знака %.
   Введите «SAVE20 не работает» и посмотрите пояснение в проверке рекламы.
   Отрицания распознаются по ограниченному словарю. Всегда читайте контекст.

3. Для своих файлов откройте исходный SRT и переводы одного монтажа.
   Выберите оригинал. Укажите обозначения языков в очереди, например de и uk.
   В проверке рекламы задайте интервал и нужные языки через запятую.
   Введите обязательные и запрещённые фразы по одной на строку.
   «Добавить всем» сохраняет прежние условия и добавляет новые также к оригиналу.
   «Скопировать во все файлы» заменяет списки. Списки можно откатить.
   «Сохранить бриф» переносит условия активной дорожки, интервал, нужные языки
   и лимиты чтения в отдельный файл. Условия могут быть конфиденциальными.

4. Откройте замечание. Проверьте сумму, цитату, паузу на карте времени.
   В «Решение» запишите автора и пояснение. Историю видно под редактором.
   После правки текста или правил прежние решения остаются в журнале,
   но перестают закрывать риски. Подтвердите контекст условий в каждой дорожке.
   Запустите очередь повторно. Частичный результат требует внимания.
   «Проверки пройдены» относится только к выполненным правилам SRT.

5. Выберите нужный перевод и нажмите «Пакет для клиента».
   По умолчанию ZIP содержит сводку HTML, таблицу CSV, review.json с номерами
   вопросов и SHA256SUMS.txt. Имена файлов, авторы, комментарии и реплики
   исключены. Поставьте галочку, только если хотите вложить выбранный перевод.
   При структурной ошибке или без повторной проверки вложение недоступно.
   Сводка с открытыми вопросами служит для обсуждения. Файл сохранит браузер.
   Проверьте папку загрузок. Для повтора заново откройте пакет.

6. Внутренний архив, сам проект и ответы модели содержат текст. Не отправляйте
   их вместо клиентской сводки. Автокопия включается добровольно и хранится
   без шифрования в %APPDATA%\CueCheck2\draft.json. Она общая для этого
   профиля Windows. Последняя запись заменяет предыдущую. Сохраняйте важные
   версии отдельно. Восстановление и удаление копии находятся вверху окна.

7. Видео и локальные модели необязательны. Один новый ролик в день.
   Проверки SRT без дневного лимита. Модели в архив не включены.
   Оплата и продажа ключей отключены. Облачной синхронизации нет.

 • From brief to delivery
One source and up to 29 target tracks within import limits. Assign languages in the queue. Required languages refer to targets. Save a local brief per target, including exact case-sensitive required terms, case-insensitive forbidden substrings, target codes, time window for required terms and reading limits. Forbidden phrases apply to the entire track. Copying or merging applies term lists to all tracks including the source. Time and reading settings are global. A link-count difference or a cue with no time overlap is a review signal only. Required terms touching the edge of the window or near known negative phrases are flagged. No rule can prove meaning.

The queue reparses generated text, checks comparisons and hashes output. Resume after stopping. A saved project restores completed tracks after rechecking hashes. Edited text, reference, language labels or brief changes invalidate decisions across tracks. Decisions are self-attributed local notes, not signatures. Loaded project data is not authoritative. AI flags require human review. AI results are not automatically applied. A fresh rules-only project does not imply that optional audio or model checks ran.

Use Client pack for a summary without names, comments or subtitle text. Opt in to include one target SRT. Review the state and open items before delivery. Private ZIP includes source copies reconstructed with detected line endings, edits, project, current model outputs and checksums. Mixed line endings may be normalized. Autosave is opt-in, local and unencrypted. Only one rolling draft is kept per OS profile. Keep manual versions too.

Build from studio with Python build.py, then go build -buildvcs=false -trimpath -o CueCheck.exe . on Windows x64. Run python test_delivery.py and python test_states.py on Linux with Chromium and Playwright for the client pack, revision, state and recovery tests. Optional Ollama responses must be JSON with risk, source, target, reason and uncertainty. Invalid or ungrounded quotations are rejected. Test fixtures simulate the responses. No model accuracy guarantee.
