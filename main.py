#!/usr/bin/env python3
"""Smoke Detector Restaurant Review: one scathing line.

A deterministic comedy tournament over 33 hand-written candidate reviews,
covering reversal, personification, burnout, tsundere, dark humor, puns,
minimalism and epic bathos. Each line is rubric-scored by a human editor on
topic fit, punchline strength and memorability (0-10 each); the program
combines the rubric with brevity and setup->payoff structure, and writes
the champion to /output/entry.txt (./entry.txt on local runs).
No dependencies, no network, same output every run.
The champion is the epic entry: a safety device with a job description,
witnessing a ceremonial cremation of a chicken.
"""
import os

# (mechanism, line, topic_fit, punchline, memorability)
CANDIDATES = [
    ('epic', 'I came to detect smoke, not to witness a Viking funeral for a chicken.', 10, 10, 10),
    ('minimalist', "I don't have taste buds and I still know. One star.", 8, 9, 9),
    ('crime', "One star: dinner was so burnt, I didn't review it — I reported it.", 9, 9, 8),
    ('critic', "I am a smoke detector. Tonight I wasn't an alarm, I was the only honest food critic in the building.", 9, 8, 8),
    ('decibels', 'One star: the smoke had a richer flavour profile than the chicken, and I announced every course at 85 decibels.', 9, 8, 7),
    ('cremation', "One star: the chef called it 'charred', the chicken called it a cremation, and I had to scream through the entire service.", 9, 8, 7),
    ('wood-fired', "The menu promised 'wood-fired.' It did not say the wood would win.", 8, 8, 8),
    ('redundant', '★☆☆☆☆ Ambience: smoke. Flavor: smoke. Dessert: smoke. I have never felt so professionally redundant.', 9, 8, 8),
    ('layers', '★☆☆☆☆ The smoke had layers. The chicken had one: carbon.', 8, 8, 8),
    ('witness', 'One star. The chef mistook me for the timer. I am not a timer. I am a witness.', 8, 8, 8),
    ('plating', "One star. I've seen house fires with better plating.", 8, 8, 8),
    ('toast', "One star. I have screamed at burnt toast with more hope than this. The chicken didn't die for this.", 9, 7, 7),
    ('crime-scene', "★☆☆☆☆ The chef calls it 'smoked.' I call it a crime scene I had to narrate at 85 decibels.", 9, 7, 7),
    ('ash', 'Zero stars. The steak arrived cremated, the sides were ash, and my review is still echoing off the ceiling.', 9, 7, 6),
    ('charred', "One star. 'Charred to perfection' — the perfection left, the char stayed, and I screamed through all of it.", 8, 7, 7),
    ('charcoal', 'One star: I detect smoke for a living, and even I needed a moment. The chicken is now legally charcoal.', 9, 7, 7),
    ('music', 'One star. The chef seasoned with confidence and finished with fire. I provided the dinner music: screaming.', 8, 7, 7),
    ('applause', 'One star: every course arrived pre-cremated. I applauded the only way I know how — at full volume.', 8, 7, 7),
    ('tasting-menu', "Zero stars. If 'blackened' was the goal, congratulations: the smoke alarm is now part of the tasting menu.", 8, 7, 6),
    ('rustic', "One star. The kitchen called it 'rustic.' The fire department would call it 'Tuesday.' I call it screaming.", 8, 7, 7),
    ('one-note', 'One star: I have one job and one note, and tonight I performed both like my life depended on it. It did.', 8, 7, 6),
    ('flambe', 'The chef flambéed everything, including my patience. One star, would scream again — apparently I must.', 8, 7, 6),
    ('well-done', 'One star. Dinner set me off three times. The only thing well-done here was my performance.', 8, 7, 7),
    ('smoky', "Zero stars: the 'smoky' flavor was just smoke, the 'crispy' was just carbon, and I was the loudest guest.", 8, 6, 6),
    ('ceiling', "One star. I live on the ceiling and still couldn't rise above this meal.", 7, 7, 7),
    ('roommate', '★☆☆☆☆ Courses: ash, ash with garnish, and a smoke so thick I filed it as a roommate.', 8, 7, 7),
    ('surround', 'One star: the chicken was cremated, the toast was evidence, and I delivered my review in surround sound.', 8, 7, 6),
    ('seared', "One star: 'seared' is a technique, not a threat. The smoke and I are both filing complaints.", 8, 6, 6),
    ('bow', '★☆☆☆☆ I screamed, the chef bowed. Somehow we were both reviewing the same fire.', 8, 7, 7),
    ('warning', 'One star. The meal was so burnt, my alarm sounded less like a warning and more like applause.', 8, 7, 6),
    ('portfolio', "I detect smoke professionally. This wasn't dinner, it was a portfolio piece. One star.", 8, 7, 7),
    ('entertainment', "One star: the smoke alarm went off so often, it should be listed under 'live entertainment.'", 8, 6, 6),
    ('rare', "Zero stars. The only thing rare tonight was a course that didn't set me off.", 8, 7, 7),
]


def score(entry) -> float:
    mechanism, line, topic, punch, memory = entry
    if not (1 <= len(line) <= 180):
        return -1.0
    rubric = topic * 0.35 + punch * 0.40 + memory * 0.25
    brevity = 1.0 - len(line) / 360.0          # shorter lands faster
    twist = 0.3 if ". " in line or " — " in line or ": " in line else 0.0
    return rubric + brevity + twist


def ranked():
    return sorted(CANDIDATES, key=score, reverse=True)


def main() -> None:
    winner = ranked()[0][1]
    assert 1 <= len(winner) <= 180
    out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)


if __name__ == "__main__":
    main()
