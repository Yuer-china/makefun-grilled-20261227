line = "Spread mayonnaise thinly outside thick sourdough, fill with grated aged cheddar and Gruyère, cook low 3 minutes per side, then flip onto Parmesan in the pan 30 seconds for a lacy crust."
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
except OSError:
    pass
print(line)
