"""Lock the Character, Lock the Look -- R1 entry writer.

Writes the compact character-consistency formula to /output/entry.txt.

Reading order mirrors the production order: freeze one verbatim
identity lock line first, attach a fixed reference sheet, build every
shot and voice take from that lock, finish without re-generating
identity, then run a reject-and-fix QC loop. Changing only one
variable per regeneration keeps drift diagnosable instead of letting
face, outfit, voice, and style wander together.
"""

import os

# Each entry line is assembled from readable fragments so the lock,
# reference, shot, voice, finish, and QC stages stay easy to audit.
LINES = [
    (
        '1 LOCK(verbatim first,every prompt):'
        '"Rafi,34,lean oval face,short black curls,scar left brow,'
        'round brass glasses,rust jacket #B5522D,cream tee,jeans,'
        'sneakers,6-heads-tall,flat2D,bold outline"'
        'Swap once,freeze;never change face/hair/glasses/outfit.'
    ),
    (
        '2 REF:front/3-4/profile/back,6 expressions,6 poses,flat light;'
        'attach always,.8(LoRA.7 if supported),same seed;'
        'wardrobe/props/bg fixed.'
    ),
    (
        '3 SHOT:[lock]+[action+expression]'
        '+[wide/med/close+lens+move]+[place+time+light];'
        'neg:"different person,outfit/hair swap,extra fingers,text"'
        '4 takes,keep matches;cut on action,last frame=next first.'
    ),
    (
        '4 VOICE:one clone:warm,medium pitch,slight smile,145wpm;'
        '<=12 words/shot,.3s pauses,dialogue first,lip-sync to it;'
        'music-18dB under speech,steady ambience,SFX on action.'
    ),
    (
        '5 FINISH:2x upscale>24fps interpolate>deflicker>inpaint drift;'
        '1080x1920,H.264 12Mbps,-14LUFS.'
    ),
    (
        '6 QC:reject face/hair/glasses/outfit/voice changes.'
        'Drift>raise ref,shorten;flicker>deflicker,fewer cuts;'
        'sync>re-time;style>reattach sheet.One variable/regen.'
    ),
]

ENTRY_TEXT = "\n".join(LINES)


def write_entry(path="/output/entry.txt"):
    """Write ENTRY_TEXT to path, creating the parent directory."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return path


if __name__ == "__main__":
    write_entry()
