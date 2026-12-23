## CueCheck Studio 2.0 · Windows beta

Did $15 turn into $50 in translation? Compare SRT tracks locally and review mismatched prices before exporting.

[Download Windows x64 ZIP](./CueCheck-Windows-beta.zip?raw=true) · [Watch the 16-second demo](./CueCheck.mp4?raw=true) · [Quick start in 7 languages](./STUDIO.md) · [Studio source](./CueCheck-Studio-source.zip?raw=true)

Unsigned preview. One distinct video per day. No Python required for Studio. Windows testing is pending. Optional AI tools require separate setup. Sales are closed.

---

# CueCheck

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
