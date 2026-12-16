def choose(prompt, choices):
    """Ask until the player chooses one of the available options."""
    choice = input(prompt).strip().lower()
    while choice not in choices:
        choice = input("Please choose " + ", ".join(choices) + ": ").strip().lower()
    return choice


def continue_story():
    print("Joe got left behind. You and Case stand your ground and prepare to fight.")
    print("The keys rise from the ice, their faces familiar but impossible to place.")
    print("One key twists in the air. Its face is Mateo O'Algo, but it is not the Mateo you knew.")
    print("The creature lunges, and the fight begins.")
    print()

    first_choice = choose(
        "Do you strike the key-creature, dodge its attack, or shield Case? ",
        ["strike", "dodge", "shield"],
    )

    if first_choice == "strike":
        print("You swing at the key-creature. It spins away, and one of its teeth")
        print("clinks against the ice. The creature's face flickers, revealing Mateo")
        print("for one terrible second.")
        print()
        second_choice = choose(
            "Do you attack its glowing center, grab Mateo's key, or call out to him? ",
            ["center", "key", "call"],
        )

        if second_choice == "center":
            print("You smash the glowing center. The creature collapses into a storm of")
            print("keys, and the cave falls silent. Case pulls you away before the ice cracks.")
            print("You escape with the truth: Mateo's body was taken, but his humanity")
            print("was still fighting inside the creature.")
        elif second_choice == "key":
            print("You seize Mateo's key. For a moment, the creature freezes and whispers,")
            print("'Don't let them turn the lock.' You twist the key, opening a hidden tunnel.")
            print("You and Case escape, but the key-creature follows you into the dark.")
            print("The fight is over for tonight, but the mystery has only begun.")
        else:
            print("You shout Mateo's name. The creature stops, and a human voice answers")
            print("from inside it. Mateo tells you to run while he still has control.")
            print("Case grabs your arm, and together you race back toward the ship.")
            print("Behind you, Mateo's voice becomes a scream, then a metallic clicking.")

    elif first_choice == "dodge":
        print("You duck beneath the creature's arm. It crashes into a wall of ice,")
        print("revealing a narrow passage glowing with blue light.")
        print()
        second_choice = choose(
            "Do you follow the passage, trap the creature, or use the passage to escape? ",
            ["follow", "trap", "escape"],
        )

        if second_choice == "follow":
            print("You follow the glowing passage and discover a hive of key-creatures.")
            print("At its center sits a giant lock shaped like the Europa station.")
            print("Case realizes the creatures are trying to unlock the ship. You both")
            print("return to warn the crew and prepare a defense.")
        elif second_choice == "trap":
            print("You lure the creature into the passage and collapse the tunnel behind it.")
            print("The ice shakes, but the creature's key-teeth slice through the wall.")
            print("You barely escape as it bursts free, now angrier than before.")
        else:
            print("You race through the passage and reach the ship just before the creature")
            print("can catch you. Case seals the hatch, but a tiny key slips through the gap.")
            print("Somewhere inside the ship, a lock begins to turn.")

    else:
        print("You throw yourself in front of Case. The creature's key-arm hits your")
        print("shield and sends a burst of energy through your suit.")
        print()
        second_choice = choose(
            "Do you return the energy, use your radio, or keep shielding Case? ",
            ["energy", "radio", "shield"],
        )

        if second_choice == "energy":
            print("You channel the energy back into the creature. Its key-arm snaps off,")
            print("and the creature recoils. You and Case escape while it struggles to rebuild.")
        elif second_choice == "radio":
            print("You call the ship and send a warning. The crew answers with an emergency")
            print("pulse that freezes every key-creature in the cave for five seconds.")
            print("You use the opening to drag Case to safety.")
        else:
            print("You keep shielding Case until the creature tires. Then you see its face")
            print("change from Mateo's to Joe's. The creature has been hunting the team.")
            print("You and Case break away, but now you know Joe is somewhere in the cave.")
