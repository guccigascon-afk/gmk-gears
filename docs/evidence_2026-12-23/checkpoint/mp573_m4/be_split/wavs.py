"""Product WAVs of the MP573 audit-4b evidence: sine at the circuit input in volts -> mp573_render 48 kHz, mode 0, gain 0, trim 0 dB -> last 48000 samples, float32.
usage: wavs.py <mp573_render> <outdir> [<reference evidence dir>]"""
import subprocess, sys, os, numpy as np
from scipy.io import wavfile
exe, out = sys.argv[1:3]; ref = sys.argv[3] if len(sys.argv) > 3 else None; SEC = float(os.environ.get('SEC', '1')); VFS = float(os.environ.get('VFS', '13.794'))
for f, dbu, d in ((1000, 4, '1k'), (1000, 14, '1k'), (1000, 18, '1k'), (15000, 10, '15k')):
    n = int(48000 * SEC); x = 2 ** .5 * .7745966692414834 * 10 ** (dbu / 20) * np.sin(2 * np.pi * f * np.arange(n) / 48000) / VFS; x.tofile(out + '/i.f64')
    r = subprocess.run([exe, '48000', '0', '0', '0', out + '/i.f64', out + '/o.f64'], capture_output=True, text=True); y = np.fromfile(out + '/o.f64')[-48000:].__mul__(VFS).astype(np.float32)
    os.makedirs(f'{out}/audit4b_prod_{d}', exist_ok=True); wavfile.write(f'{out}/audit4b_prod_{d}/prod_{dbu}.wav', 48000, y); print(f, dbu, 'dBu', r.stderr.strip(), y[:3], abs(y).max())
    if ref: z = wavfile.read(f'{ref}/audit4b_prod_{d}/prod_{dbu}.wav')[1]; print('   against reference: max diff', abs(y - z).max(), 'identical' if (y == z).all() else '')
