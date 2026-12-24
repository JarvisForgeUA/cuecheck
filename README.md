# CueCheck Studio 2.0 · Beta 8

**The ticket costs $15. Why do the subtitles say $50?** Compare the original SRT and its translations on your computer. Review differences in prices, signs and timing, then save corrected copies.

[**Download for Windows x64**](./CueCheck-2.0-beta.8-Windows.zip?raw=true) · [Download the SRT-only HTML](./CueCheck-Offline-beta.8.html?raw=true) · [16-second demo](./CueCheck.mp4?raw=true)

1. Extract the ZIP and run `CueCheck.exe`, or open the downloaded HTML locally for SRT-only work. Studio requires no Python.
2. Select **Try demo**. At 00:02 change the German price from $50 to $15. Check the discount separately.
3. For your own files, select a reference track. Review uncertain matches manually. Use **Summary without filenames or text** for issue counts. The full ZIP includes subtitle text.

4. Set required terms, forbidden phrases and expected languages. Run the review queue. Open an issue to record a decision, then recheck after changes.
5. **Client pack** defaults to a text-free report. Add only the selected translation if needed. Private ZIP and project files contain full text. Optional local autosave stores one unencrypted draft.

6. Check timing after gaps, preview a shift, save client presets and review repeated warnings. Local review links work on this PC for one hour. Send encrypted summary keys separately. 
7. Check **before vs. after**, negation, prices, travel direction and selected colors with optional local review. The model alone missed 5 of 23 changes in a 44-pair regression suite. Rules covered those examples after tuning. Always verify new translations manually.

[Quick start in 7 languages](./GUIDE-2.0-beta.8.md) · [Source and tests](./CueCheck-2.0-beta.8-source.zip?raw=true) · [SHA-256](./SHA256SUMS-beta.8.txt)

Free preview. One distinct video per day, no daily quota on SRT checks. Sales are closed. The Windows build is unsigned. [Windows Server 2022 and 2025 startup and Edge checks](https://github.com/JarvisForgeUA/cuecheck/actions/runs/51603506870) passed. UI tested in Chromium on Linux. Windows 10/11 desktop testing pending. Optional local AI requires separate tools and models. Automated checks can miss mistakes.

---

# CueCheck · Python CLI

Catch timing mistakes in UTF-8 SubRip subtitles before exporting a video. Runs offline with Python 3.10+ and the standard library. Files stay unchanged.

## Try it

Download the repository, open a terminal in its folder and run

```sh
python cuecheck.py demo.srt
```

Expected output

```text
demo.srt:6 overlap
```

The second caption starts 100 ms before the first disappears. Change its start from `00:00:01,900` to `00:00:02,000` and run again to see `OK`.

## Batch checks

```sh
python cuecheck.py --json english.srt russian.srt
```

Each JSON record contains a file path and issues with a one-based line number and code. Read errors have a null line. Exit codes are 0 for clean files, 1 for findings and 2 for input errors.

Checks include empty files, missing or nonsequential cue numbers, malformed timestamps, empty captions, nonpositive duration, ordering and overlaps. A timestamp inside caption text suggests a missing blank line.

Use plain SRT with comma milliseconds and blank lines between cues. Positioning extensions and WebVTT are unsupported. Intentional overlaps may be flagged. After a structural error, fix it and recheck because later diagnostics may be incomplete.

## Contribute

Run `python -m unittest -v`. For a bug report, include a minimal fictional SRT sample, Python version, expected output and actual output. Please leave private transcripts out of issues. Include a regression case with parser changes.

## По-русски

Скачай проект и запусти в его папке `python cuecheck.py demo.srt`. На Windows можно использовать `py` вместо `python`. В примере на строке 6 субтитры пересекаются на 0,1 секунды. Исправь начало второго фрагмента на `00:00:02,000` и повтори проверку. Для своего файла замени demo.srt на путь к нему в кавычках. Сохраняй субтитры в UTF-8.

## Українською

Запусти `python cuecheck.py demo.srt` у папці проєкту. У Windows можна замінити `python` на `py`. Програма вкаже на рядок 6, де другий субтитр з’являється на 100 мілісекунд зарано. Зміни час його початку на `00:00:02,000` і повтори перевірку. Для власних субтитрів вкажи шлях до файлу в кодуванні UTF-8. Програма лише читає файл.
