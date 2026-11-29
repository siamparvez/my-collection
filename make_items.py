"""Numista CSV export theke items.js banano.

Use:  python make_items.py Shoron_export.csv
Photo rakhun images/ folder e, naam: <N-number>-1.jpg, <N-number>-2.jpg ...
(jemon images/1789-1.jpg). Script nijei oi photo gulo item er sathe jure dibe.
"""
import csv, glob, json, os, re, sys

if len(sys.argv) < 2:
    sys.exit("Use: python make_items.py your_numista_export.csv")

def fmt(v):
    try:
        f = float(v)
        s = ('%g' % f) if f < 1 else str(int(f)) if f == int(f) else '%g' % f
        if '.' not in s and len(s) > 3:
            s = f'{int(s):,}'.replace(',', ' ')
        return s
    except ValueError:
        return v

rows = list(csv.reader(open(sys.argv[1], encoding='utf-8-sig')))[1:]
items, order = {}, []
for x in rows:
    n = x[6].replace('N# ', '').strip()
    if not n:
        continue
    g = x[26] or '—'
    q = int(x[24] or 1)
    if n in items:
        d = dict(items[n]['g'])
        d[g] = d.get(g, 0) + q
        items[n]['g'] = list(d.items())
        continue
    kind = 'coin' if 'coin' in x[8].lower() else 'note'
    yr = x[19] or x[9]
    m = re.search(r'\d{4}', yr)
    hue = sum(map(ord, x[0])) * 7 % 360
    coin = kind == 'coin'
    size = (f'{x[13]} mm' if coin else f'{x[14]} × {x[15]} mm') if (x[13] or x[14]) else ''
    imgs = sorted(glob.glob(f'images/{n}-*'))
    item = dict(id=int(n), kind=kind, name=x[7], country=x[0], year=yr,
                y=int(m.group()) if m else 0, den=fmt(x[4]), cur=x[3], mat=x[11],
                size=size, wt=(x[12] + ' g') if coin and x[12] else '', ref=x[5], n=n,
                note=x[23], g=[(g, q)],
                c=[f'hsl({hue},{18 if coin else 45}%,{48 if coin else 32}%)',
                   f'hsl({hue},{15 if coin else 40}%,{82 if coin else 72}%)'])
    if imgs:
        item['img'] = [p.replace('\\', '/') for p in imgs]
    items[n] = item
    order.append(n)

data = [items[n] for n in order]
js = json.dumps(data, ensure_ascii=False, indent=1).replace('<', '\\u003c')
open('items.js', 'w', encoding='utf-8').write('const ITEMS=' + js + ';\n')
print(f'{len(data)} item items.js e lekha holo, {sum(1 for d in data if "img" in d)} ta item e photo ache.')
