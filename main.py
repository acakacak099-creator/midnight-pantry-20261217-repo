import os

ENTRY = """MIDNIGHT TUNA-CHILI SPAGHETTI (serves 1, 12 min)
You need: 90g spaghetti, 1 small tin tuna in oil (80g), 2 garlic cloves sliced, 1/2 tsp chili flakes, 2 tbsp stale breadcrumbs, 1 tbsp olive oil, salt, squeeze of lemon or 1 tsp vinegar.
1. Boil spaghetti in well-salted water 1 minute less than the packet says. Save a mug of pasta water.
2. Meanwhile fry breadcrumbs in olive oil 2 min until golden; tip onto a plate.
3. Same pan, low heat: tuna oil + garlic + chili, 1 min until fragrant, not brown. Add tuna, break into flakes.
4. Drain pasta into the pan with 60ml pasta water. Toss hard 1 min until glossy and clinging.
5. Lemon/vinegar, taste for salt, shower with crumbs. No lemon? A pinch of sugar wakes it up too. Eat from the pan.
Pro tip: that starchy water IS the sauce. Splash, toss, splash, toss — glossy means right; oily puddles mean one more splash and 20 more seconds of tossing.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
