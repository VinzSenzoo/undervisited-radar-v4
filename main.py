import json, glob
from math import log

def ols(a):
  n = len(a)
  m = (n - 1) / 2
  d = (n ** 3 - n) / 12
  y = [log(x + 1) for x in a]
  s = sum((i - m) * x for i, x in enumerate(y)) / d
  return s, sum(y) / n + s * m, 1 + 4 / d

for f in glob.glob('/input/*.in'):
  data = json.load(open(f))['games']
  e = sorted(ols(g['daily_visits'])[0] for g in data if g['visits'] >= 25e3 and all(g['daily_visits']))
  m = e[len(e) // 2] if e else 0
  r = []
  for g in data:
    v = g['visits']
    a = [x for x in g['daily_visits'] if x]
    if m >= -.017 and v < 25e3 and len(a) >= 5 and all(b < max(35, 3.5 * x) for x, b in zip(a, a[1:])):
      s, y, d = ols(a)
      u = log((min(g['favorites'] / v, .1) + .005) * min(g['avg_session_min'], 21))
      t = g['days_since_release'] - 14
      r.append((log(1e5 - v) - y - (6.8 + .9 * u) * (s - m) / d - .48 * u - (t > 0 and .22 * log((sum(a[-3:]) + 3) * t / 3 / (v - sum(a) + t))), g['id']))
  json.dump([i for j, (x, i) in enumerate(sorted(r)[:10]) if j < 2 or x <= 3.9 + 17 * m], open(f'/output{f[6:-2]}out', 'w'))
