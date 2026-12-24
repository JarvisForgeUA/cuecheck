# CueCheck Studio 2.0 | Offline SRT subtitle checker for Windows

**Would you catch a $15 price translated as $50?** Open the demo and compare the original with the German track at 00:02. Correct the price in the editor and watch the review count change. Check the missing percent sign separately.

[Watch the 16-second illustration](CueCheck.mp4) · [Windows x64 beta](CueCheck-2.0-beta.8-Windows.zip) · [Source and tests](CueCheck-2.0-beta.8-source.zip)

Extract the Windows ZIP, read START.txt and run CueCheck.exe. Keep the console open. The browser connects to a local server. No Python needed. One distinct video per day, repeat opens allowed. SRT checks are free. Sales are closed. Unsigned preview. Optional local speech and translation models require separate downloads and are still experimental. Always review results.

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


## Beta 7 | Local review
Compare nearby cues after subtitle gaps of 800 ms or longer. Preview a global translation shift before applying it. A nearby cue may belong to another sentence. Check the video first. The desktop audio check needs a separate ffmpeg.exe. It reports peak, RMS and quiet intervals below −40 dBFS lasting at least 400 ms. It does not identify speech.

Save client presets under distinct names. Filter the review queue, inspect recurring rule types across current tracks and export decisions. Review links grant bearer access on the same machine for up to one hour. Collect responses before revoking the room or closing the server. No cloud accounts. Share an encrypted HTML summary separately from its key. Anyone with both can open the copy indefinitely. Keep project JSON private.

Experimental model warnings may miss negation, deadlines and prices. Always review manually. The optional CUECHECK_LLAMA=1 adapter expects llama-server on loopback port 18087. With a running local model, CUECHECK_LIVE=1 go test -v -run TestLiveModel evaluates 44 synthetic pairs. A failed expectation means the model did not meet the test criterion. Do not use this check to approve delivery.


## Beta 8 | Translation warnings
The optional local model answers one question per pair. An exact YES or NO is required. Incomplete or unexpected responses fail the check. The app uses the original text for both quotes. It normalizes trailing currency signs for inference and checks digit groups, selected negative expressions, before/after markers, selected color words and travel direction separately. These signals can override a model YES. They require the desktop model check to run successfully. The basic subtitle comparison still works without AI.

The 44 synthetic pairs in live_test.go are regression examples, including cases used to improve the rules. They do not measure accuracy on unseen work. Full-track review groups cues into independent 20-second windows. Translations can move between windows. Some idioms, units, inflections and numbers written as words may be missed. Verify each warning and all critical claims yourself. No automatic acceptance or payment.
CueCheck Studio 2.0 • Бета 8 для Windows x64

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

8. Карта синхронизации. Выберите перевод, проверьте места после пауз от
   0,8 с между субтитрами. Сравните ближайший по времени оригинал с переводом
   и откройте фрагмент видео. Сдвиг применяется ко всей дорожке перевода.
   Если ошибка только в одной реплике, исправьте её отдельно.
9. Для замера звука нужен отдельный ffmpeg.exe рядом с CueCheck.exe.
   На выделенном отрезке до 10 минут проверьте уровень и тихие участки
   от 0,4 с ниже −40 дБFS. Это не определяет, какие слова произнесены.
10. В библиотеке задайте имя клиента и сохраните правила. Для новой
    версии используйте другое имя. Проверьте настройки перед применением.
11. В очереди проверок отберите вопросы, просмотрите повторяющиеся
    замечания по дорожкам проекта и выгрузите историю решений.
12. Локальная комната работает только на этом компьютере до часа.
    Любой, кто получил ссылку, получает её права. Проверьте ответы
    до закрытия комнаты. Отзовите ссылки по окончании работы.
13. Для клиента сохраните зашифрованную сводку HTML. Отправьте ключ
    отдельно другим способом. Скачать ключ заново после его потери нельзя.
    Переданную копию отозвать нельзя. Файл проекта содержит исходный текст,
    не отправляйте его вместо сводки.
14. Модель может пропускать отрицания, сроки и цены. Даже ответ «none»
    требует ручной сверки. Сборка не подписана. Продажи отключены.

15. В Beta 8 выберите оригинал и перевод. В панели видео и ИИ запустите
    проверку перевода. Для неё нужны локальные Ollama и qwen2.5:3b
    либо отдельно настроенный llama-server. Модели в архив не входят.
    Для каждого фрагмента показаны причины предупреждения. Например,
    сравните «до» и «после» или «прибытие» и «отправление». Если сигналов
    нет, всё равно сверьте перевод. Окна по 20 секунд могут разделить фразу.
    При ошибке модели не считайте фрагмент проверенным. Экспорт JSON
    содержит тексты субтитров. Не передавайте его без разрешения клиента.
