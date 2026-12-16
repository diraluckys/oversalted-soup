import os

TEXT = """1. Ladle out one third of the salty broth and set it aside; top the pot back up with the same amount of hot water.
2. Add 2 peeled, diced potatoes and 1 sliced carrot; simmer 10 minutes until just tender.
3. Stir in 1 teaspoon sugar, 1 tablespoon lemon juice or vinegar, and 100 ml cream or plain yogurt if you have it.
4. Taste. Still salty? Repeat step 1 once more, then serve over plain rice or with unsalted bread.
Why it works: dilution actually lowers the salt concentration, while acid, sweetness and fat stop the remaining salt from dominating."""
assert 1 <= len(TEXT.split()) <= 120
# Gate: numbered steps with amounts and a time, ordinary staples only, one why-it-works line.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
