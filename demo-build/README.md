# Rebuilding the demos

The demos are made from the product files in the private product repos.

1. Clone `KidsLearningMegaBundle`, `SproutMathPracticeK8`, `HostKit`, `RestaurantKit` and this repo side by side, and update the paths at the top of `build_all_demos.py`.
2. `python3 build_all_demos.py` rebuilds every demo except the Learning Journal.
3. `python3 build_journal_demo.py <kids_journal_crayon.html> ../kids-journal/index.html` rebuilds the Learning Journal demo.

Demo limits for each tool are set in `build_all_demos.py`. The shared banner, watermark, popup and caps are in `demo_kit.py`.

For CrayonTalk, Sprout Math and the Learning Journal, `strip.py` removes the locked content from the demo file itself, so it can't be recovered from the page source.
