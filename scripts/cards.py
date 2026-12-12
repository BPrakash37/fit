"""Builds the README cards: the users progress card (from the live counter) and the Try now card.
Run by .github/workflows/users-card.yml every hour. Standard library only."""
import json, math, os, sys, urllib.request, datetime

COUNTER = 'https://script.google.com/macros/s/AKfycbwYQu36QpfjS02j-u6a9WRsM7adSjk140ue4J_cVmn6kfwxjx4zwY9p9dx5ixmNshY/exec?raw=1'
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    'dark':  {'bg': '#161b22', 'line': '#30363d', 'ink': '#f0f6fc', 'ink2': '#9198a1', 'track': '#30363d'},
    'light': {'bg': '#ffffff', 'line': '#d1d9e0', 'ink': '#1f2328', 'ink2': '#59636e', 'track': '#e6eaef'},
}
GREEN, BLUE, PURPLE, RED = '#30d158', '#0a84ff', '#7d7aff', '#ff453a'

def logo(x, y, size):
    """Logo A: three dials (Recovery, Strain, Sleep) around an A, as inline SVG."""
    k = size / 100
    out = [f'<g transform="translate({x},{y}) scale({k:.4f})"><rect width="100" height="100" rx="22" fill="#000"/>']
    start, gap = -math.pi / 2, 0.42
    for col, frac in ((GREEN, .40), (BLUE, .30), (PURPLE, .30)):
        a0, a1 = start + gap / 2, start + frac * 2 * math.pi - gap / 2
        p0 = (50 + 36 * math.cos(a0), 50 + 36 * math.sin(a0)); p1 = (50 + 36 * math.cos(a1), 50 + 36 * math.sin(a1))
        large = 1 if a1 - a0 > math.pi else 0
        out.append(f'<path d="M{p0[0]:.2f} {p0[1]:.2f}A36 36 0 {large} 1 {p1[0]:.2f} {p1[1]:.2f}" fill="none" stroke="{col}" stroke-width="8.5" stroke-linecap="round"/>')
        start += frac * 2 * math.pi
    out.append('<path d="M39 65L50 35L61 65" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
               '<circle cx="50" cy="53.6" r="3.5" fill="#fff"/></g>')
    return ''.join(out)

def frame(t, w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
            f'<g font-family="{FONT}">{body}</g></svg>\n')

def users_card(t, n, mx, day):
    left, full = max(0, mx - n), n >= mx
    bar = 464 * min(1, n / mx) if mx else 0
    accent = RED if full else GREEN
    status = 'Full: sign-ups closed' if full else f'{left} left'
    body = (f'<text x="28" y="40" font-size="15" fill="{t["ink2"]}">Places taken</text>'
            f'<text x="536" y="40" font-size="12" fill="{t["ink2"]}" text-anchor="end">Updated {day}</text>'
            f'<text x="28" y="86" font-size="40" font-weight="700" fill="{t["ink"]}">{n}<tspan font-size="20" font-weight="400" fill="{t["ink2"]}" dx="8">of {mx}</tspan></text>'
            f'<text x="536" y="84" font-size="17" font-weight="700" fill="{accent}" text-anchor="end">{status}</text>'
            f'<rect x="28" y="104" width="508" height="10" rx="5" fill="{t["track"]}"/>'
            f'<rect x="28" y="104" width="{max(10, bar * 508 / 464):.1f}" height="10" rx="5" fill="{accent}"/>')
    return frame(t, 564, 140, body, f'{n} of {mx} places taken')

def try_card(t):
    body = (logo(24, 22, 56) +
            f'<text x="98" y="46" font-size="19" font-weight="700" fill="{t["ink"]}">Open the dashboard</text>'
            f'<text x="98" y="70" font-size="14" fill="{t["ink2"]}">Free · sign in with your Google account</text>'
            f'<rect x="420" y="30" width="118" height="40" rx="20" fill="{GREEN}"/>'
            f'<text x="479" y="55.5" font-size="15" font-weight="700" fill="#000" text-anchor="middle">Try now</text>')
    return frame(t, 564, 100, body, 'Try now: open the Fitbit Air Dashboard')

def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cards')
    os.makedirs(root, exist_ok=True)
    try:
        with urllib.request.urlopen(COUNTER, timeout=30) as r:
            d = json.load(r)
        n, mx = int(d['users']), int(d['max'])
    except Exception as e:
        print('Counter not reachable, keeping the old card:', e); return 0
    day = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30))).strftime('%-d %b %Y')
    for name, t in THEMES.items():
        open(os.path.join(root, f'users-{name}.svg'), 'w').write(users_card(t, n, mx, day))
        open(os.path.join(root, f'try-{name}.svg'), 'w').write(try_card(t))
    open(os.path.join(root, 'logo.svg'), 'w').write(
        '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">' + logo(0, 0, 120) + '</svg>\n')
    print(f'{n}/{mx} on {day}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
