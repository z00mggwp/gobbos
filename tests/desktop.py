"""Tells whether a screenshot shows the GobbOS desktop. Usage: desktop.py START.ppm NOW.ppm"""
import sys


def read(path):
    data = open(path, 'rb').read()
    fields, at = [], 0
    while len(fields) < 4:
        end = min(i for i in (data.find(b' ', at), data.find(b'\n', at)) if i >= 0)
        fields.append(data[at:end])
        at = end + 1
    assert fields[0] == b'P6' and fields[3] == b'255', fields
    return int(fields[1]), int(fields[2]), data[at:]


def pixel(picture, x, y):
    width, height, data = picture
    i = (int(y * (height - 1)) * width + int(x * (width - 1))) * 3
    return tuple(data[i:i + 3])


def near(a, b, distance=18):
    return all(abs(p - q) <= distance for p, q in zip(a, b))


start, now = read(sys.argv[1]), read(sys.argv[2])
bar = [pixel(now, x, 0.012) for x in (0.3, 0.5, 0.65)]
ground = [pixel(now, x, 0.985) for x in (0.01, 0.99)]
steam = max((pixel(now, x, y) for x in (0.84, 0.87, 0.9, 0.93) for y in (0.13, 0.17, 0.2)), key=lambda p: p[1])
checks = {
    'the picture changed since the start': start[2] != now[2],
    f'the bar at the top is dark green {bar}': all(near(p, (18, 36, 24), 22) for p in bar),
    f'the wallpaper is dark at the bottom {ground}': all(near(p, (3, 10, 5)) for p in ground),
    f'the reactor glows {steam}': steam[1] > 140 and steam[1] > steam[2] + 60,
}
for text, ok in checks.items():
    print('ok  ' if ok else 'FAIL', text)
sys.exit(not all(checks.values()))
