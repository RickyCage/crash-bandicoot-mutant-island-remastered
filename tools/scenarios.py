"""The oracle's scenarios for Crash Bandicoot Mutant Island (`j2pk oracle`, `j2pk verify`).

SYS_PROPS are what the original class files see (oracle.sys.* = System.getProperty, oracle.prop.* =
the manifest); scenario(seed, ticks) is the scripted input, the same for both sides.
"""
import random

from j2pk.script import DOWN, FIRE, LEFT, NUM, RIGHT, SOFT_L, SOFT_R, UP, mash, tap

# The JAR's manifest, as game_host.h's appProperty table (keep the two the same).
MANIFEST = {"Manifest-Version": "1.0", "Created-by": "06151706", "MicroEdition-Configuration": "CLDC-1.0", "MicroEdition-Profile": "MIDP-1.0", "MIDlet-Name": "Crash Mutant Island", "MIDlet-Version": "1.0.1", "MIDlet-Vendor": "[ANDREW-LVIV] / Glu Mobile", "MIDlet-1": "Crash Mutant Island,/i.png,Crashmi", "MIDlet-Data-Size": "5000", "MIDlet-Icon": "/i.png", "Glu-Locale": "multi", "Glu-Idle-Threshold": "0", "ProvisionX-Highscore-gameCode": "crashmi", "Glu-Game": "crashmi", "Glu-Wap-Type": "2", "Glu-Softkey-Reverse": "false", "MIDlet-Info-URL": "http://andrew-lviv.net"}
SYS_PROPS = {"oracle.sys.microedition.platform": "NokiaN80", **{"oracle.prop." + k: v for k, v in MANIFEST.items()},
             "oracle.width": "352", "oracle.height": "416"}


def boot(events, start):
    """TODO: the presses from the splash screens to gameplay. Returns the next free tick."""
    t = start
    for _ in range(10):
        tap(events, t, FIRE)
        t += 20
    return t + 20


def scenario(seed, ticks):
    rng = random.Random(seed)
    events = []
    t = boot(events, 150)
    move = [LEFT, RIGHT, RIGHT, UP, DOWN, FIRE, FIRE, NUM[0], NUM[5]]
    if seed % 3 == 0:
        move += [SOFT_L, SOFT_R]   # menus
    mash(events, rng, t, ticks, move)
    return events
