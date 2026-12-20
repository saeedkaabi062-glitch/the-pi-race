"""Reconstruction of The Pi Race. Run with Python 3.9+."""
import csv
import math
from pathlib import Path

STEPS = [10, 15, 20, 30, 50, 75, 100, 150, 200, 300, 500, 750, 1000, 1500, 2000, 3000, 5000]
COLORS = ['#38bdf8', '#2dd4bf', '#fbbf24', '#c4b5fd']


def estimates(n):
    """Use n terms, factors or midpoint samples per estimate."""
    if not isinstance(n, int) or n < 1:
        raise ValueError('Use a positive integer')
    basel = math.sqrt(6 * math.fsum(1 / k**2 for k in range(1, n + 1)))
    wallis = 2 * math.prod(4*k*k / (4*k*k - 1) for k in range(1, n + 1))
    midpoints = [(i + 0.5) / n for i in range(n)]
    circle = 4 * math.fsum(math.sqrt(1 - x*x) for x in midpoints) / n
    # The integral on the entire real line equals sqrt(pi).
    # Cutting it off at +/-4 leaves a small, persistent tail error.
    integral = 8 * math.fsum(math.exp(-(8*x - 4)**2) for x in midpoints) / n
    return {'Gaussian': integral**2, 'Quarter-circle': circle,
            'Basel': basel, 'Wallis': wallis}


def chart(rows):
    def x(n):
        return 82 + 640 * math.log(n / 10, 500)

    def y(error):
        return 64 - 36 * math.log10(error)

    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 420" font-family="sans-serif" font-size="15" fill="#cbd5e1">',
             '<title>Absolute error by step count on logarithmic axes</title>',
             '<rect width="760" height="420" rx="16" fill="#071323"/>']
    for j in range(0, 9, 2):
        h = y(10**-j)
        parts.append(f'<path d="M82 {h}h640" stroke="#274056"/><text x="22" y="{h+5}">1e-{j}</text>')
    for n in [10, 50, 100, 500, 1000, 5000]:
        parts.append(f'<text text-anchor="middle" x="{x(n)}" y="378">{n}</text>')
    for j, (name, color) in enumerate(zip(rows[10], COLORS)):
        parts.append(f'<text fill="{color}" x="{82+163*j}" y="32">{name}</text>')
        points = " ".join(f"{x(n):.2f},{y(abs(values[name]-math.pi)):.2f}" for n, values in rows.items())
        parts.append(f'<polyline fill="none" stroke="{color}" stroke-width="3" points="{points}"/>')
    parts.append('<text x="400" y="406" text-anchor="middle">Step count · lower error is better</text></svg>')
    return ''.join(parts)


if __name__ == '__main__':
    folder = Path(__file__).resolve().parent
    results = {n: estimates(n) for n in STEPS}
    with (folder / 'results.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['steps', 'method', 'estimate', 'absolute_error'])
        for n, values in results.items():
            for method, value in values.items():
                writer.writerow([n, method, value, abs(math.pi - value)])
    (folder / 'error.svg').write_text(chart(results), encoding='utf-8')
    for method, value in results[5000].items():
        print(f'{method:16} {value:.12f}   error {abs(value-math.pi):.4g}')
