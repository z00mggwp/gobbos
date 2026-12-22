"""Tests desktop.py with drawn pictures: it must accept a desktop and refuse a menu, a black screen and a login screen."""
import subprocess
import sys
import tempfile
from pathlib import Path

W, H = 200, 120


def picture(bar, sky, ground):
    rows = []
    for y in range(H):
        color = bar if y < 4 else sky if y < 60 else ground
        rows.append(bytes(color) * W)
    return f'P6\n{W} {H}\n255\n'.encode() + b''.join(rows)


night, green, dark = (10, 30, 16), (20, 84, 46), (18, 36, 24)
menu = picture(night, night, night)
cases = {
    'desktop': (picture(dark, green, night), 0),
    'menu': (menu, 1),
    'black': (picture((0, 0, 0), (0, 0, 0), (0, 0, 0)), 1),
    'wallpaper without a bar': (picture(green, green, night), 1),
    'another desktop': (picture(dark, (20, 90, 160), (20, 90, 160)), 1),
}
with tempfile.TemporaryDirectory() as folder:
    start = Path(folder, 'start.ppm')
    start.write_bytes(menu)
    for name, (data, want) in cases.items():
        now = Path(folder, 'now.ppm')
        now.write_bytes(data)
        r = subprocess.run([sys.executable, str(Path(__file__).with_name('desktop.py')), str(start), str(now)], capture_output=True, text=True)
        assert r.returncode == want, f'{name}: {r.stdout}{r.stderr}'
print('desktop.py: all tests passed')
