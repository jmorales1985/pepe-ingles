"""Records every fixed phrase of Pepe as audio/<hash>.mp3.
Usage: python voces.py phrases.json OUT_DIR MODELS_DIR
phrases.json is the output of Plus.phrases() in the browser console.
Voices: Kokoro v1.0 "af_bella" (Apache-2.0) and Piper es_MX "claude" (Apache-2.0)."""
import json, os, subprocess, sys
import numpy as np, sherpa_onnx
from piper import PiperVoice, SynthesisConfig

phrases, out, models = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
k = models + '/kokoro-multi-lang-v1_0/'
# Words missing from the English lexicon would be skipped silently
EXTRA = {'amanda': 'ə m ˈ æ n d ə', 'donut': 'd ˈ O n ˌ ʌ t', 'dogs': 'd ˈ ɔ ɡ z',
    'cherries': 'ʧ ˈ ɛ ɹ i z', 'tv': 't ˌ i v ˈ i', 'achoo': 'ə ʧ ˈ u', 'animals': 'ˈ æ n ə m ə l z', 'blub': 'b l ˈ ʌ b', 'brr': 'b ɹ ˈ ɜ ɹ', 'carrots': 'k ˈ æ ɹ ə t s', 'choo': 'ʧ ˈ u', 'doo': 'd ˈ u',
    'gets': 'ɡ ˈ ɛ t s', 'hoo': 'h ˈ u', 'makes': 'm ˈ A k s', 'minutes': 'm ˈ ɪ n ə t s', 'pajama': 'p ə ʤ ˈ ɑ m ə', 'pancakes': 'p ˈ æ n k ˌ A k s',
    'parrots': 'p ˈ æ ɹ ə t s', 'pepe': 'p ˈ ɛ p A', 'pling': 'p l ˈ ɪ ŋ', 'shh': 'ʃ', 'sloths': 's l ˈ ɔ θ s', 'unicorns': 'j ˈ u n ɪ k ˌ ɔ ɹ n z',
    'wants': 'w ˈ ɑ n t s', 'wheee': 'w ˈ i', 'zzz': 'z z z'}
lex = open(k + 'lexicon-us-en.txt', encoding='utf-8').read()
with open(k + 'lexicon-us-en.txt', 'a', encoding='utf-8') as f:
    for w, ph in EXTRA.items():
        if f'\n{w} ' not in lex: f.write(f'{w} {ph}\n')
en = sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
    kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=k + 'model.onnx', voices=k + 'voices.bin', tokens=k + 'tokens.txt',
        data_dir=k + 'espeak-ng-data', lexicon=k + 'lexicon-us-en.txt', lang='en-us'), num_threads=2)))
es = PiperVoice.load(models + '/vits-piper-es_MX-claude-high/es_MX-claude-high.onnx')
# (voice, speed) that sounded clearest for some isolated words, checked with Whisper
PICK = {'Elephant': (2, .9), 'Monkey': (2, .9), 'Yellow': (2, .9), 'Eight': (2, 1), 'Egg': (2, 1), 'Eyes': (2, .9), 'Mouth': (1, .8),
        'Foot': (2, 1), 'Tooth': (3, .9), 'Hair': (2, .7), 'Penguin': (2, .7), 'Moon': (2, 1), 'Whale': (3, .9)}
PITCH = 1.25  # a little girl's voice: recorded slower, then sped up, so there is no stretching noise

def norm(x):
    x = np.asarray(x, np.float32); on = np.where(np.abs(x) > 0.004)[0]
    x = x[max(0, on[0] - 2400):on[-1] + 2400]
    loud = x[np.abs(x) > 0.02]; x = x * (0.16 / np.sqrt(np.mean(loud ** 2)))
    return np.tanh(x * 1.0) * 0.95

os.makedirs(out, exist_ok=True)
for lang, text, name in phrases:
    if os.path.exists(f'{out}/{name}.mp3'): continue
    if lang == 'en':
        t = text if text[-1] in '.!?' else text + '!'  # isolated words come out cleaner as exclamations
        sid, speed = PICK.get(text, (2, 0.8 if len(text) < 14 else 0.9)); a = en.generate(t, sid=sid, speed=speed / PITCH); x, sr = a.samples, a.sample_rate
    else:
        ch = list(es.synthesize(text, SynthesisConfig(length_scale=1.05 * PITCH))); x, sr = np.concatenate([c.audio_float_array for c in ch]), ch[0].sample_rate
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-',
        '-af', f'asetrate={int(sr * PITCH)},aresample=24000,adelay=60,apad=pad_dur=0.08', '-b:a', '56k', f'{out}/{name}.mp3'],
        input=norm(x).astype(np.float32).tobytes(), check=True)
