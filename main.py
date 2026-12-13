import os

LINE = "Fridge light, 3 a.m.: yes, that was the last cold lasagna, yes, 'checking the expiry date' counted as eating it, and at breakfast the cat takes the fall."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
