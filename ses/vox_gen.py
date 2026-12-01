# VoxCPM2 ile "C" anlatıcı sesiyle seslendirme.
# Kullanım: python ses/vox_gen.py <proje_klasoru> [bolum_id ...]
#   proje klasöründe script.js (SCRIPT: [{id, lines:[{s, v}]}]) olmalı.
#   Çıktı: <proje>/vox_lines/<id>_NN.wav (satır satır) ve <proje>/vo/<id>.wav + .mp3 (bölüm, satır arası 0,45 sn).
import json, subprocess, os, sys, time
import numpy as np, soundfile as sf, torch
torch.set_num_threads(os.cpu_count() or 4)
from voxcpm import VoxCPM
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, 'ref_C.wav')
REF_TEXT = open(os.path.join(HERE, 'ref_C.txt'), encoding='utf-8').read().strip()
proj = os.path.abspath(sys.argv[1]); only = sys.argv[2:]
os.chdir(proj)
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, device="cpu", optimize=False)
sr = m.tts_model.sample_rate
S = json.loads(subprocess.run(['node', '-e', "const S=require('./script.js');console.log(JSON.stringify(S.map(c=>({id:c.id,lines:c.lines.map(l=>(l.v||l.s))}))))"], capture_output=True, text=True).stdout)
os.makedirs('vox_lines', exist_ok=True); os.makedirs('vo', exist_ok=True)
for c in S:
    if only and c['id'] not in only: continue
    parts = []
    for i, txt in enumerate(c['lines']):
        f = f"vox_lines/{c['id']}_{i:02d}.wav"
        if not os.path.exists(f):
            t = time.time()
            w = m.generate(text=txt, reference_wav_path=REF, prompt_wav_path=REF, prompt_text=REF_TEXT, cfg_value=2.0, inference_timesteps=10)
            sf.write(f, w, sr); print('line', c['id'], i, round(time.time() - t, 1), round(len(w) / sr, 2), flush=True)
        w, _ = sf.read(f); parts += [w, np.zeros(int(0.45 * sr))]
    a = np.concatenate([np.zeros(int(0.2 * sr))] + parts)
    sf.write(f"vo/{c['id']}.wav", a, sr)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f"vo/{c['id']}.wav", '-b:a', '192k', f"vo/{c['id']}.mp3"])
    print('chapter', c['id'], round(len(a) / sr, 1), flush=True)
print('ALL_DONE', flush=True)
