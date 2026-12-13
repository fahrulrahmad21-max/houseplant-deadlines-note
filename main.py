import os

LINE = "You're not behind, you're a houseplant with deadlines: water, sunlight, floss, and stop reading emails in bed."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
