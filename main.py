"""The keys explain themselves, from the wrong side of the door."""
import os as operating_system

EXCUSE = "Forgive me, I was on the kitchen hook beside your Tuesday grocery list when the deadbolt clicked and whispered 'stay,' and nobody has ever asked me to stay without immediately turning me."

def write_entry():
    operating_system.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE)

if __name__ == '__main__':
    write_entry()
