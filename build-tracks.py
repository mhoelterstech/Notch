import json, os, re
exts = ('.mp3', '.wav', '.ogg', '.m4a', '.flac')
os.makedirs('tracks', exist_ok=True)
items = []
for f in sorted(os.listdir('tracks'), key=str.lower):
    stem, ext = os.path.splitext(f)
    if ext.lower() in exts:
        items.append({'name': re.sub(r'_+', ' ', stem).strip(), 'file': f})
with open('tracks/tracks.json', 'w') as out:
    json.dump(items, out, indent=1)
print(len(items), 'tracks listed')
