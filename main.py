import sys
import textwrap

import fight
import hide
import run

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
    "March 29, 2011: We are now starting to explore the cave and we hear strange clicking noises , which leads us to go back to the ship and gather more equipment.",
    "March 30, 2011: We have gathered more equipment and descend deeper into the cave, but then Mateo got separated from the rest of the crew.",
    "March 31, 2011: As we explore deeper into the cave we hear Mateo scream's , but moments later we see him walk out of the cave unharmed.",
    "April 1, 2011: As Mateo comes back we notice he is acting a bit off.",
    "April 2, 2011: The crew goes back to the ship , and now we are spending the day resting and refueling our energy.",
    "April 3, 2011: We then wake up to a strange clicking sound , then Mateo goes to investigate the sound.",
    "April 4, 2011: It's already been a day and Mateo still hasn't returned so we pack our equipment and head out the next day.",
    "April 5, 2011: A whole day of searching for Mateo has turned up empty.",
    "April 6, 2011: While searching for Mateo, Case sees what he thinks is a sparkly block of cheese.",
    "April 7, 2011: After making camp, we decide to investigate 'The big cheese.' As we get closer we realize these arent sparkles, they're keys?!",
    "April 8, 2011: We ran back to the ship, weaving through rocks, and once we were there we had a choice to make:",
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
    if entry.startswith("April 8, 2011"):
        choices = {
            "fight": fight,
            "run": run,
            "hide": hide,
        }
        choice = input("Fight, Run, or Hide: ").strip().lower()
        while choice not in choices:
            choice = input("Please choose Fight, Run, or Hide: ").strip().lower()
        print()
        choices[choice].continue_story()
        print()
    if index < len(journal_entries) - 1:
        input("Press Enter to continue...")
