#!/usr/bin/env python3
"""A smoke detector reviews the restaurant that set it off.

Second draft, rebuilt as a small judging machine: every candidate is
tagged with the comic mechanism it uses, scored on three editor marks,
then nudged by two mechanical bonuses. The winner is written out as a
single line of at most 180 characters, exactly as the brief demands.
"""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Review:
    mechanism: str
    text: str
    topic: int
    punch: int
    memory: int


FIELD = [
    Review("epic", "I came to detect smoke, not to witness a Viking funeral for a chicken.", 10, 10, 10),
    Review("deadpan", "One star. I have no nose, and even I could tell something had gone wrong.", 9, 8, 8),
    Review("bureaucrat", "Incident report filed. The kitchen calls it dinner; the ceiling calls it evidence.", 8, 8, 7),
    Review("romance", "We meet again, burnt toast. One star, and please stop calling me at 3 a.m.", 8, 7, 7),
    Review("hostage", "Five courses, four alarms. I was not a guest, I was a warning system with a view.", 9, 8, 7),
    Review("therapy", "The chef and I need couples counselling. He burns, I scream, nobody changes.", 8, 8, 8),
    Review("gambler", "I bet on the soup. The soup was on fire. One star, house wins again.", 7, 7, 6),
    Review("chef", "The menu said 'flame-kissed'. The flames proposed marriage and moved in.", 8, 8, 7),
    Review("librarian", "Shh, I whispered, at ninety decibels, because the library was also on fire.", 7, 8, 7),
    Review("union", "Third alarm this week. My union rep says the ceiling is a hostile workplace.", 8, 7, 7),
    Review("ghost", "The smoke had more presence than the seasoning. I applauded until my battery died.", 8, 7, 6),
    Review("dramatic", "Act one: appetiser. Act two: inferno. Act three: me, screaming the reviews.", 8, 7, 7),
    Review("accountant", "Ambience: 2. Service: 4. Combustion: a perfect, terrifying 10.", 8, 8, 7),
    Review("cat", "The chicken knocked itself off the menu and into legend. One star.", 7, 7, 7),
    Review("weather", "Forecast for table six: heavy smoke, chance of evacuation, no dessert.", 8, 7, 6),
    Review("bouncer", "I tried to keep the smoke out. The kitchen had already put it on the guest list.", 8, 7, 6),
    Review("museum", "Tonight's special is now a permanent exhibit in the Museum of Regret.", 7, 7, 7),
    Review("dentist", "Open wide, said nobody, while the steak achieved the texture of a hockey puck.", 7, 6, 5),
    Review("pilot", "Ladies and gentlemen, we are descending through smoke. The chicken did not make it.", 8, 7, 7),
    Review("gardener", "The herbs were fresh. Then they were ash. A very short farm-to-table story.", 7, 7, 6),
    Review("detective", "The butler did not do it. The chef did, with the broiler, in the kitchen.", 8, 8, 7),
    Review("monk", "I sought silence on the ceiling. Dinner provided enlightenment and third-degree smoke.", 7, 6, 6),
    Review("salesman", "One star, but act now and I will scream about the side dishes absolutely free.", 7, 7, 6),
    Review("grandma", "Sweetie, even your grandfather's wartime cooking had less smoke than this.", 7, 7, 7),
    Review("referee", "Foul on the kitchen: excessive burning, unnecessary alarm, five-yard penalty.", 7, 7, 6),
    Review("pirate", "The chicken has been sent to Davy Jones. The smoke remains to tell the tale.", 7, 6, 6),
    Review("scientist", "Hypothesis: dinner. Result: carbon. Conclusion: one star, repeat never.", 8, 8, 7),
    Review("landlord", "I live rent-free on this ceiling and still feel overcharged for tonight.", 8, 7, 7),
    Review("poet", "Ode to a chicken, briefly flame, then ash, then my eternal screaming.", 7, 6, 7),
    Review("mechanic", "Good news: the alarm works. Bad news: it had to prove it four times.", 9, 8, 7),
    Review("spy", "Cover blown. The smoke signalled every agent in the building, twice.", 7, 7, 6),
    Review("teacher", "F for flavour, A for arson. See me after class, and bring a fire extinguisher.", 8, 8, 7),
    Review("minimal", "One star. I screamed. Enough said.", 8, 7, 8),
]

WEIGHTS = {"topic": 0.35, "punch": 0.40, "memory": 0.25}


def judge(entry: Review) -> float:
    """Editor marks first, then brevity and a setup-payoff bonus."""
    if not 1 <= len(entry.text) <= 180:
        return -1.0
    marks = (entry.topic * WEIGHTS["topic"]
             + entry.punch * WEIGHTS["punch"]
             + entry.memory * WEIGHTS["memory"])
    brevity = 1.0 - len(entry.text) / 360.0
    turn = 0.3 if any(mark in entry.text for mark in (". ", " — ", ": ")) else 0.0
    return marks + brevity + turn


def leaderboard():
    """Every review, best first; ties keep the earlier entry ahead."""
    return sorted(FIELD, key=judge, reverse=True)


def champion() -> str:
    """The single line the detector finally agrees to scream."""
    winner = leaderboard()[0]
    assert winner.mechanism == "epic"
    return winner.text


def main() -> None:
    line = champion()
    assert 1 <= len(line) <= 180
    folder = "/output" if os.path.isdir("/output") else "."
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
