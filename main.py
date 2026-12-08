print("Darren Watkins Jr., Mateo O'Algo, Forrest Waldron, Joe Bartolozzi, and Case Baker set of on their misson to Jupiters moon Europa to investigate the possibility of life existing beneath its icy surface.")
character = input("Who do you want to play as? (Darren, Mateo, Forrest, Joe, Case): ")
if character.strip().lower() == "darren":
    import Darren
if character.strip().lower() == "mateo":
    import Mateo
if character.strip().lower() == "forrest":
    import Forrest
if character.strip().lower() == "joe":
    import Joe
if character.strip().lower() == "case":
    import Case