import os

TEXT = """One Pan, One Perfect Omelette (serves 1)
You need: 3 eggs, 1 tbsp milk, 1/4 tsp fine salt, 1 tsp butter, 30 g grated cheese, 2 tbsp chopped spring onion, black pepper.
1. Whisk eggs, milk and salt 20 seconds until just blended, no foam.
2. Heat a 20 cm nonstick pan on medium-low 1 minute; add butter and swirl until foaming, not brown.
3. Pour in eggs. Stir gently with a spatula for 20 seconds, then stop. Cook 60-90 seconds until edges set and centre still glossy.
4. Scatter cheese and spring onion. Fold in half, slide onto a warm plate, rest 30 seconds.
Variations: (a) Spanish: add 60 g diced cooked potato and 1/4 tsp smoked paprika before folding. (b) Herb: swap cheese for 1 tbsp chopped dill and a squeeze of lemon.
Tips: low heat keeps it golden and tender; stop while the top looks slightly wet, carryover heat finishes it; never press the fold, or it turns rubbery."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
