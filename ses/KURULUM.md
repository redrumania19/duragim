# Bir Kıssa anlatıcı sesi "C" (VoxCPM2)

Bu klasör, Bir Kıssa videolarında kullanılan **C** anlatıcı sesini her oturumda aynı şekilde üretmek içindir.

- Model: [VoxCPM2](https://github.com/OpenBMB/VoxCPM) (OpenBMB, Apache-2.0, ticari kullanıma açık), Türkçe destekli.
- Ses: Hiçbir gerçek kişinin kopyası değildir. VoxCPM2'nin "ses tasarımı" özelliğiyle şu tariften üretildi:
  "A deep baritone male voice, authoritative yet soft, cinematic documentary narration, steady pace".
- Aynı sesi tutan şey `ref_C.wav` kaydı ve onun metni `ref_C.txt`'dir. Tarifi yeniden yazmak her seferinde farklı bir ses üretir; bu yüzden hep bu referans kullanılır.

## Kurulum (GPU gerekmez, CPU'da çalışır)

Varsayılan bulut ortamının açılış betiği bunu otomatik yapar: `/opt/vox` sanal ortamı hazır gelir (`. /opt/vox/bin/activate`). Elle kurmak gerekirse:

```bash
python3 -m venv vox && . vox/bin/activate
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install voxcpm
python -c "from huggingface_hub import snapshot_download; snapshot_download('openbmb/VoxCPM2')"   # ~4,7 GB
```

## Kullanım

```bash
. /opt/vox/bin/activate   # ya da elle kurduysan: . vox/bin/activate
python ses/vox_gen.py <proje_klasoru>            # tüm bölümler
python ses/vox_gen.py <proje_klasoru> intro outro # sadece belirli bölümler
```

- Hız: 4 çekirdekli CPU'da 1 sn ses ≈ 3,5 sn üretim (10 dakikalık video ≈ 35-40 dk).
- Satırlar `vox_lines/` içinde tek tek saklanır; bozuk çıkan bir satırın dosyasını silip betiği yeniden çalıştırmak yalnızca o satırı yeniden üretir.
- Sonrasında hizalama: projedeki `process.py` (faster-whisper) `vo/<id>.mp3` dosyalarından satır zamanlarını çıkarır.
