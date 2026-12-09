import sys
import textwrap

intro = [
    "Darren Watkins Jr., Mateo O'Algo, Forrest Waldron, Joe Bartolozzi, and Case Baker set of on their misson to Jupiters moon Europa to investigate the possibility of life existing beneath its icy surface.",
    "As a private journalist, you tag along on the mission to document the journey and findings of these five astronauts.",
    "The team boards the spacecraft and begins their journey to Europa, facing numerous challenges along the way, including navigating through space debris and dealing with the psychological effects of long-term space travel.",
    "After days of travel, the team finally arrives at Europa and begins their exploration of the moon's icy surface.",
    "They discover evidence of life.",
]

journal_entries = [
    "March 26, 2011: We have found some signs of  life on Jupiter's moon Europa. We are hopeful to discover more about these life forms as we explore.",
    "March 27, 2011: Today we found a cave with some strange lock shaped holes in the walls. Tomorrow we will get the lights and other equiment set up in the cave.",
    "March 28, 2011: We have set up the lights and other equipment in the cave. We are now ready to explore the cave and see what we can find.",
]

if sys.stdout.isatty():
    print("\033[2J\033[3J\033[H", end="")

print("MISSION TO EUROPA")
print("=================")
print()

for line in intro:
    print(textwrap.fill(line, width=72))
    print()

input("Press Enter to continue to the journal...")

for index, entry in enumerate(journal_entries):
    print(textwrap.fill(entry, width=72))
    print()
    if index < len(journal_entries) - 1:
        input("Press Enter to continue...")