"""ElevenLabs TTS (owner's subscription, set up 2026-12-05). The API key is a network secret on the environment (header
xi-api-key for api.elevenlabs.io, injected by the proxy): never put a key in code or files.
One request per line (no batch mis-splits). Cached by (model, voice, settings, text) in .cache/eleven so a re-run never
spends characters twice. Starter plan: ~32k characters/month, so check `python3 tools/eleven.py quota` before long jobs.
Usage in an episode JSON: "engine": "eleven", "voice_id": "<id>", "model": "eleven_v4", optional "language": "ta",
"stability": 0.5, "similarity": 0.75, "speed": 1.0.
CLI: python3 tools/eleven.py quota | voices | say <voice_id> <model> "<text>" [out.wav]"""
import hashlib, json, subprocess, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = 'https://api.elevenlabs.io/v1'
CACHE = ROOT / '.cache' / 'eleven'


def _req(path, body=None):
    r = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                               headers={'xi-api-key': 'placeholder', 'Content-Type': 'application/json'}, method='POST' if body is not None else 'GET')
    with urllib.request.urlopen(r, timeout=180) as f:
        return f.read()


def quota():
    d = json.loads(_req('/user/subscription'))
    return d['character_limit'] - d['character_count'], d['character_limit'], d['next_character_count_reset_unix']


def say(text, voice_id, model='eleven_v4', language='ta', stability=0.5, similarity=0.75, speed=1.0):
    CACHE.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1(json.dumps([model, voice_id, language, stability, similarity, speed, text], ensure_ascii=False).encode()).hexdigest()[:16]
    wav = CACHE / f'{key}.wav'
    if wav.exists():
        return wav
    body = {'text': text, 'model_id': model, 'voice_settings': {'stability': stability, 'similarity_boost': similarity, 'speed': speed}}
    if language:
        body['language_code'] = language
    mp3 = _req(f'/text-to-speech/{voice_id}?output_format=mp3_44100_128', body)
    (CACHE / f'{key}.mp3').write_bytes(mp3)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(CACHE / f'{key}.mp3'), '-ac', '1', '-ar', '44100', str(wav)], check=True)
    return wav


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'quota':
        left, lim, reset = quota(); import datetime
        print(f'{left} of {lim} characters left; resets {datetime.datetime.utcfromtimestamp(reset):%Y-%m-%d %H:%M} UTC')
    elif cmd == 'voices':
        for v in json.loads(_req('/voices'))['voices']:
            lab = v.get('labels') or {}
            print(v['voice_id'], '|', v['name'], '|', v.get('category'), '|', lab.get('gender'), lab.get('language'))
    elif cmd == 'say':
        p = say(sys.argv[4], sys.argv[2], sys.argv[3])
        if len(sys.argv) > 5: subprocess.run(['cp', str(p), sys.argv[5]], check=True)
        print(p)
