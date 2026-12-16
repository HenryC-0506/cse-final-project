import sys
import select
import termios
import tty
from random import choices


RED = "\033[31m"
RESET = "\033[0m"


def _read_keypress(timeout):
    if not sys.stdin.isatty():
        ready, _, _ = select.select([sys.stdin], [], [], timeout)
        if not ready:
            return None
        return sys.stdin.read(1)

    original_settings = termios.tcgetattr(sys.stdin)
    try:
        tty.setcbreak(sys.stdin.fileno())
        ready, _, _ = select.select([sys.stdin], [], [], timeout)
        if not ready:
            return None
        return sys.stdin.read(1)
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, original_settings)


def _quick_time_event(keys=None, timeout=2):
    if keys is None:
        keys = choices(("A", "W", "S", "D"), k=6)

    print(f"{RED}QUICK TIME! Steer the escape pod around the asteroids!{RESET}")
    print(f"{RED}A = left, W = up, S = down, D = right{RESET}")
    for key in keys:
        direction = {"A": "left", "W": "up", "S": "down", "D": "right"}[key]
        print(f"{RED}Steer {direction} ({key})!{RESET}", flush=True)
        pressed = _read_keypress(timeout)
        if pressed is None or pressed.lower() != key.lower():
            print(f"{RED}An asteroid strikes the escape pod!{RESET}")
            return False
    print(f"{RED}You weave through the asteroids!{RESET}")
    return True


def _print_story(lines):
    for index, line in enumerate(lines, start=1):
        print(line)
        if index % 3 == 0:
            input("Press Enter to continue...")


def continue_story():
    while True:
        _print_story([
            "You turn and run back through the rocks.",
            "You make it back to the ship safely, but you are exhausted and need to rest.",
            "You stop to catch your breath and take a moment to rest before continuing.",
            "You start running again turning around to see if you can find the others, but you don't see them anywhere.",
            "You continue running, hoping to find the others or reach safety.",
            "After what feels like hours of running, you finally see the ship in the distance.",
            "You run towards the ship, hoping to find the others and make it back safely.",
            "You finally reach the ship and find the others waiting for you.",
            "After looking around you can't find Mateo or Joe, but you can't worry about that right now and you just hope they show up soon.",
            "Case tells you, Forest, and Darren that he's going to fight off the keys",
            "Darren says he is going to run and Forest says he is going to hide.",
            "You and Darren make your way to the escape pod.",
            "Darren goes to grab the supplies need for the journey home.",
            "He tells you that if he takes too long to come back, you should leave without him.",
            "You wait for 20 minutes and Darren still hasn't returned.",
            "You hear Case screaming 'RELOADING!' and assume that Darren is fighting off the keys.",
            "You decide to leave without Darren and make your way to the escape pod.",
            "You make it to the escape pod and start the launch sequence.",
            "You launch the escape pod, but an asteroid field blocks your path.",
        ])
        if _quick_time_event():
            print("The pod clears the asteroid field, and you make your way back to Earth.")
            return
        print("The pod was hit! Restarting the run story...")