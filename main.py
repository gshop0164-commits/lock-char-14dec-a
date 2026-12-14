import os

ENTRY = """LOCK-LOOK: Pip,9,round face,copper bob+teal bow,freckles,amber eyes,mustard overalls,red scarf,3.5-head proportions.
1 REF SHEET: front/side/back/3-4 + 6 expressions (joy,fear,anger,sad,surprise,neutral), palette #E8A317/#0E7C7B/#C0392B; 1 hero frame=identity anchor. Never redesign mid-story.
2 SHOT: "[Pip desc verbatim]+[action]+[CU/MS/WS,35mm,slow push-in]+[place,time,warm key,soft shadow]+[2D painterly,clean line] NEG:extra fingers,morphing face,outfit change,text"
3 CONTINUITY: fixed seed+character ref/LoRA 0.7-0.85 every shot; locked wardrobe/prop list; end-frame=next start-frame; reuse bg plate, move only camera.
4 SOUND: one voice (young,bright,150wpm); dialogue recorded first, 0.3s pauses, lip-sync to waveform; ambience -28dB, music ducked -18dB, SFX on beats.
5 QC: reject face/outfit drift; denoise flicker, interpolate 12->24fps, upscale 1080p H.264, -14LUFS.
FIX: drift->ref up,motion down; bad lips->shorten line; flicker->lock seed,slow camera."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
