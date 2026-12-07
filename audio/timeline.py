# Sergeant Stubby picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 3.914, 2: 9.136, 3: 13.363, 4: 18.244, 5: 21.93, 6: 26.384, 7: 30.81, 8: 33.102, 9: 36.02, 10: 40.418, 11: 42.596, 12: 46.339, 13: 51.59, 14: 55.988, 15: 60.556}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[1]                       # Yale camp
SETTING_END = SENT[3]  # sail for France
HOOP = SENT[2]
SLIP = SENT[2]  # drills/bugle
BURST = 12.195  # salute
BURST_SENT = 36.02
BLAST = 17.788  # coal bin pop-out
WALL = 19.005  # caught on deck
GALLONS = SENT[5]  # trenches
WAVE = SENT[6]  # warned of gas/shells
TEA = 27.749  # shells
WAKE = SENT[12]  # hospital
SNAP = 37.8  # spy grabbed
DIED2 = SENT[14]
LUCKILY = SENT[7]
UNLUCKY = SENT[8]
VAT = SENT[10]  # smoke alarm analogy
HOOPS = SENT[10]
STRAIN = SENT[11]  # nose spotted danger
BALLOON = 52.773  # parades swell
POP = 54.236  # medals clink
AFTER = SENT[12]  # hospital / return
CENTURY = SENT[13]
THEATRE = SENT[15]  # golden callback
STILL = SENT[15]
END = DUR

# music dropout: silent through the spy chase/grab, returning as
# soldiers arrive and the smoke-alarm analogy begins.
QUAKE = 36.02
DROPOUT_START = QUAKE
RETURN = 39.8  # soldiers arrived (music returns)
CRASH = SNAP
BOWL_ANALOGY = SENT[10]
LAKE = SENT[13]

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
