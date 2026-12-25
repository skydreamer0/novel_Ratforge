import os

def count_words(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            # Count non-whitespace characters
            count = len(''.join(content.split()))
            return count
    except Exception as e:
        return f"Error: {e}"

VOL9 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "章稿", "S2-深淵篇", "第9卷_墜落地")

def find_chapter(name):
    for root, _, names in os.walk(VOL9):
        if name in names:
            return os.path.join(root, name)
    return os.path.join(VOL9, name)

files = [
    find_chapter("第289章-以戰養戰.md"),
    find_chapter("第290章-消化道陷阱.md"),
    find_chapter("第291章-活死人大軍.md"),
    find_chapter("第294章-反攻號角.md"),
    find_chapter("第295章-恐懼的收割.md")
]

print("Is File Path Valid?")
for file in files:
    try:
        exists = os.path.exists(file)
        print(f"{os.path.basename(file)}: {exists}")
    except:
        print(f"Error checking path: {file}")

print("\nWord Counts (Characters):")
for file in files:
    count = count_words(file)
    print(f"{os.path.basename(file)}: {count}")
