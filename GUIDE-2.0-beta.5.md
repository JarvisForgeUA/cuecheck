# CueCheck Studio 2.0 | Offline SRT subtitle checker for Windows

**Would you catch a $15 price translated as $50?** Open the demo and compare the original with the German track at 00:02. Correct the price in the editor and watch the review count change. Check the missing percent sign separately.

[Watch the 16-second illustration](CueCheck.mp4) · [Windows x64 beta](CueCheck-2.0-beta.5-Windows.zip) · [Source and tests](CueCheck-2.0-beta.5-source.zip)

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

## Beta 5 • Save your work
Save project downloads a private JSON file with both versions of the captions, filenames, settings, terms and track selection. Open project restores them. Video, keys, undo history and AI responses are excluded. Reattach video separately.

The desktop build can review a selected pair in 20-second sections with local Ollama and qwen2.5:3b. Review the skipped count and processed total. Export before you change tracks. The review includes text. This experimental feature has been tested with simulated responses, not validated for translation accuracy.
