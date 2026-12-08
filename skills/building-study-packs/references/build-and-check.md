# Build and check commands

`scripts/build.py` only reads and writes files. You run the browser and `pdftoppm` steps below yourself, with Bash. Run them from the lecture folder; `S` is the skill folder. Quote every path, because course folders often contain spaces.

## Once per session: find a headless browser
```bash
for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
         "/Applications/Chromium.app/Contents/MacOS/Chromium" \
         "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" \
         "$(command -v google-chrome)" "$(command -v chromium)" "$(command -v msedge)"; do
  [ -x "$c" ] && CHROME="$c" && break
done; echo "$CHROME"
HEADLESS=(--headless=new --disable-gpu --no-first-run --no-default-browser-check \
          --allow-file-access-from-files --virtual-time-budget=8000)
```
Each command below also gets its own throwaway profile, `--user-data-dir="$(mktemp -d)"`, so the student's browser profile is never touched.

## PDF (explainer, quiz, key, cheat sheet)
```bash
python3 "$S/scripts/build.py" assemble "$S/assets/explainer_template.html" X.body.html X.src.html TITLE="…"
python3 "$S/scripts/build.py" inline X.src.html .X.inlined.html      # next to X.src.html, so fig/ paths resolve
"$CHROME" "${HEADLESS[@]}" --user-data-dir="$(mktemp -d)" --no-pdf-header-footer \
  --print-to-pdf="$PWD/X.pdf" "$PWD/.X.inlined.html"
rm .X.inlined.html
```

## Look at every PDF page
```bash
mkdir -p checks/pages_X && pdftoppm -png -r 80 X.pdf checks/pages_X/page
```
Then view every image. Use `-f 3 -l 7` for a page range. The same command turns slides with a garbled text layer into images you can read.

## Interactive page: build, load check, exercise
```bash
python3 "$S/scripts/build.py" assemble "$S/assets/interactive_template.html" X.body.html X.src.html KEY=COURSE-EXAM-L12 EXAM=2026-11-18 TITLE="…"
python3 "$S/scripts/build.py" inline X.src.html X.html

# load check: console errors and a screenshot
"$CHROME" "${HEADLESS[@]}" --user-data-dir="$(mktemp -d)" --enable-logging=stderr --v=0 \
  --window-size=1280,2400 --screenshot="$PWD/checks/X.png" "$PWD/X.html" 2> checks/X.console.txt
python3 "$S/scripts/build.py" console checks/X.console.txt           # must print: console errors: 0

# exercise every component and every simulation control
python3 "$S/scripts/build.py" exercise-page X.html .X.exercise.html
"$CHROME" "${HEADLESS[@]}" --user-data-dir="$(mktemp -d)" --virtual-time-budget=15000 \
  --dump-dom "$PWD/.X.exercise.html" > checks/X.dom.html 2>/dev/null
rm .X.exercise.html
python3 "$S/scripts/build.py" exercise-report checks/X.dom.html | tee checks/X.exercise.txt
```
The exercise report must show every question `OK` and `page errors: 0`. Read the simulation readouts and compare them with the course method.

Delete `checks/X.dom.html` afterwards (it's large). Keep the `.txt` reports and screenshots.

## Look at it in light and dark
```bash
for m in light:1 dark:0; do
  "$CHROME" "${HEADLESS[@]}" --user-data-dir="$(mktemp -d)" --blink-settings=preferredColorScheme=${m#*:} \
    --window-size=1100,3000 --screenshot="$PWD/checks/X.${m%%:*}.png" "$PWD/X.html" 2>/dev/null
done
```
View both screenshots: text and figures must be readable in each, with no boxed or cluttered areas.

## The quiz PDF's name
The printable quiz is written in `…_MiniQuiz_Print.body.html` (so it doesn't collide with the interactive `…_MiniQuiz.html`); print it to `…_MiniQuiz.pdf` by giving that name in `--print-to-pdf`.
