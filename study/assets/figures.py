#!/usr/bin/env python3
"""Generate the SVG figures used in the COMP 409 lessons.

Run from anywhere:  python3 assets/figures.py
It writes assets/figures/*.svg, then prints where they went.
The lesson HTML already contains a copy of each figure; regenerate and paste over
it only if you change a diagram.
"""

import pathlib


class Node:
    def __init__(s, k, ch=None, l=None, r=None):
        s.k = k; s.ch = ch; s.l = l; s.r = r; s.pos = None
        s.children = [c for c in (l, r) if c]


def build(sp):
    k = sp[0]
    if k == 'sym':
        return Node('sym', sp[1])
    if k == 'star':
        return Node('star', l=build(sp[1]))
    return Node(k, l=build(sp[1]), r=build(sp[2]))


def place(n, gapx, gapy):
    leaves = []

    def go(n):
        if not n.children:
            n.x = len(leaves) * gapx
            n.y = 0
            leaves.append(n)
            return
        for c in n.children:
            go(c)
        n.y = max(c.y for c in n.children) + 1
        n.x = (n.children[0].x + n.children[-1].x) / 2

    go(n)
    return leaves, n.y


def svg_tree(root, gapx=68, dy=52, pad=34, label=''):
    leaves, depth = place(root, gapx, dy)
    W = len(leaves) * gapx + 2 * pad
    H = depth * dy + 2 * pad + 30
    Y = lambda y: H - pad - 30 - y * dy
    o = [f'<svg class="fig" viewBox="0 0 {W:.0f} {H:.0f}" xmlns="http://www.w3.org/2000/svg"'
         f' role="img" aria-label="{label}">',
         '<g stroke="currentColor" stroke-width="1.1" fill="none" opacity=".45">']

    def ed(n):
        for c in n.children:
            o.append(f'<line x1="{n.x+pad:.1f}" y1="{Y(n.y):.1f}" x2="{c.x+pad:.1f}" y2="{Y(c.y):.1f}"/>')
            ed(c)

    ed(root)
    o.append('</g>')
    lab = {'cat': '&middot;', 'alt': '|', 'star': '*'}

    def dr(n):
        cx, cy = n.x + pad, Y(n.y)
        if n.k == 'sym':
            o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="13" class="dot"/>')
            o.append(f'<text x="{cx:.1f}" y="{cy+4.4:.1f}" text-anchor="middle" class="inv"'
                     f' font-family="ui-monospace,Menlo,monospace" font-size="11.5">{n.pos}</text>')
            o.append(f'<text x="{cx:.1f}" y="{cy+30:.1f}" text-anchor="middle" fill="currentColor"'
                     f' font-family="ui-monospace,Menlo,monospace" font-size="14.5">{n.ch}</text>')
        else:
            o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="10.5" class="inv"/>')
            o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="10.5" fill="none" stroke="currentColor"'
                     f' stroke-width="0.9" opacity=".5"/>')
            o.append(f'<text x="{cx:.1f}" y="{cy+5.6:.1f}" text-anchor="middle" fill="currentColor"'
                     f' font-family="Georgia,serif" font-size="16">{lab[n.k]}</text>')
        for c in n.children:
            dr(c)

    dr(root)
    o.append('</svg>')
    return '\n'.join(o)


def svg_dfa_min():
    X = {'A': 90, 'B': 250, 'C': 410, 'D': 570}
    Y0 = 215
    r = 24
    o = ['<svg class="fig" viewBox="0 46 660 276" xmlns="http://www.w3.org/2000/svg" role="img"'
         ' aria-label="Minimum-state automaton: four states A to D, A is the start, D is final">',
         '<defs><marker id="ar" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5"'
         ' markerHeight="6.5" orient="auto-start-reverse"><path d="M0,1.5 L9,5 L0,8.5 z"'
         ' fill="currentColor"/></marker></defs>']

    def arc(x1, x2, bend, lab_, ldy, t=0.5):
        sx, sy = X[x1], Y0
        ex, ey = X[x2], Y0
        ux = 1 if ex > sx else -1
        sx += ux * (r + 2)
        ex -= ux * (r + 4)
        cx, cy = (sx + ex) / 2, Y0 - bend
        o.append(f'<path d="M{sx:.1f},{sy:.1f} Q{cx:.1f},{cy:.1f} {ex:.1f},{ey:.1f}"'
                 ' fill="none" stroke="currentColor" stroke-width="1.35" marker-end="url(#ar)"/>')
        lx = (1 - t) ** 2 * sx + 2 * (1 - t) * t * cx + t * t * ex
        ly = (1 - t) ** 2 * sy + 2 * (1 - t) * t * cy + t * t * ey + ldy
        o.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" fill="currentColor"'
                 ' font-family="ui-monospace,Menlo,monospace" font-size="12" class="halo"'
                 ' stroke-width="4" paint-order="stroke" stroke-linejoin="round">' + lab_ + '</text>')

    def straight(x1, x2, lab_):
        ux = 1 if X[x2] > X[x1] else -1
        sx, ex = X[x1] + ux * (r + 2), X[x2] - ux * (r + 4)
        o.append(f'<path d="M{sx:.1f},{Y0} L{ex:.1f},{Y0}" fill="none" stroke="currentColor"'
                 ' stroke-width="1.35" marker-end="url(#ar)"/>')
        o.append(f'<text x="{(sx+ex)/2:.1f}" y="{Y0-9}" text-anchor="middle" fill="currentColor"'
                 ' font-family="ui-monospace,Menlo,monospace" font-size="12" class="halo"'
                 ' stroke-width="4" paint-order="stroke" stroke-linejoin="round">' + lab_ + '</text>')

    o.append(f'<path d="M10,{Y0} L{X["A"]-r-3},{Y0}" fill="none" stroke="currentColor"'
             ' stroke-width="1.35" marker-end="url(#ar)"/>')
    o.append(f'<text x="10" y="{Y0-9}" fill="currentColor" font-family="Georgia,serif"'
             ' font-size="11.5" font-style="italic">start</text>')
    straight('A', 'B', 'a')
    straight('B', 'C', 'b')
    straight('C', 'D', 'b')
    arc('C', 'B', 70, 'a', -11, t=0.26)
    arc('D', 'B', 148, 'a', -11, t=0.17)
    arc('D', 'A', 226, 'b', -11, t=0.5)
    bx = X['B']
    o.append(f'<path d="M{bx-13},{Y0+r-2} C{bx-34},{Y0+r+44} {bx+34},{Y0+r+44} {bx+13},{Y0+r-2}"'
             ' fill="none" stroke="currentColor" stroke-width="1.35" marker-end="url(#ar)"/>')
    o.append(f'<text x="{bx}" y="{Y0+r+56}" text-anchor="middle" fill="currentColor"'
             ' font-family="ui-monospace,Menlo,monospace" font-size="12" class="halo"'
             ' stroke-width="4" paint-order="stroke">a</text>')
    ax = X['A']
    o.append(f'<path d="M{ax-13},{Y0+r-2} C{ax-34},{Y0+r+44} {ax+34},{Y0+r+44} {ax+13},{Y0+r-2}"'
             ' fill="none" stroke="currentColor" stroke-width="1.35" marker-end="url(#ar)"/>')
    o.append(f'<text x="{ax}" y="{Y0+r+16}" text-anchor="middle" fill="currentColor"'
             ' font-family="ui-monospace,Menlo,monospace" font-size="12" class="halo"'
             ' stroke-width="4" paint-order="stroke">b</text>')
    for n, fin in [('A', 0), ('B', 0), ('C', 0), ('D', 1)]:
        o.append(f'<circle cx="{X[n]}" cy="{Y0}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>')
        if fin:
            o.append(f'<circle cx="{X[n]}" cy="{Y0}" r="{r-5}" fill="none" stroke="currentColor" stroke-width="1.1"/>')
        o.append(f'<text x="{X[n]}" y="{Y0+6}" text-anchor="middle" fill="currentColor"'
                 f' font-family="Georgia,serif" font-size="17" font-style="italic">{n}</text>')
    o.append('</svg>')
    return '\n'.join(o)


abb = build(('cat', ('cat', ('cat', ('cat', ('star', ('alt', ('sym', 'a'), ('sym', 'b'))),
                                       ('sym', 'a')), ('sym', 'b')), ('sym', 'b')), ('sym', '#')))
exam = build(('cat', ('cat', ('cat', ('cat', ('cat', ('star', ('alt', ('sym', 'a'), ('sym', 'b'))),
                                           ('alt', ('cat', ('sym', 'a'), ('sym', 'a')),
                                            ('cat', ('sym', 'b'), ('sym', 'b')))),
                                     ('sym', 'a')), ('sym', 'b')), ('sym', 'b')), ('sym', '#')))

OUT = pathlib.Path(__file__).resolve().parent / 'figures'
OUT.mkdir(exist_ok=True)

c = [0]


def num(n):
    if n.k == 'sym':
        c[0] += 1
        n.pos = c[0]
    for x in n.children:
        num(x)


num(abb)
open(OUT / 'tree-abb.svg', 'w').write(
    svg_tree(abb, label='Syntax tree of (a+b)*abb#: six numbered leaves, 1 a, 2 b, 3 a, 4 b, 5 b, 6 hash'))
c[0] = 0
num(exam)
open(OUT / 'tree-exam.svg', 'w').write(
    svg_tree(exam, gapx=72, dy=44, label='Syntax tree of (a+b)*(aa+bb)abb#: ten numbered leaves'))
open(OUT / 'dfa-min.svg', 'w').write(svg_dfa_min())

# ---------------------------------------------------------------------------
# Ambiguity figure: one string, two parse trees.
# ---------------------------------------------------------------------------

def svg_ambiguous():
    """Two parse trees for id + id * id, laid out top-down like the slides."""
    E = lambda *kids: ('E', list(kids))
    ID = lambda: ('id', [])          # a new leaf each time: positions are keyed by object

    t1 = E(E(ID()), ('+', []), E(E(ID()), ('*', []), E(ID())))    # id + (id * id)
    t2 = E(E(E(ID()), ('+', []), E(ID())), ('*', []), E(ID()))    # (id + id) * id

    BOXW = {'E': 26, 'id': 30, '+': 20, '*': 20}
    GAP = 26
    ROW = 40

    def width(n):
        _, kids = n
        if not kids:
            return BOXW[n[0]]
        return sum(width(k) for k in kids) + GAP * (len(kids) - 1)

    def layout(n, left, depth, pos):
        w = width(n)
        pos[id(n)] = (left + w / 2, depth)
        if not n[1]:
            return
        x = left
        for k in n[1]:
            layout(k, x, depth + 1, pos)
            x += width(k) + GAP

    o = ['<svg class="fig" viewBox="0 0 640 208" xmlns="http://www.w3.org/2000/svg" role="img"'
         ' aria-label="Two parse trees for id plus id times id: one groups the multiplication first, the other groups the addition first">']

    for tree, ox, caption in ((t1, 20, 'id + (id * id)'), (t2, 340, '(id + id) * id')):
        pos = {}
        layout(tree, 0, 0, pos)
        o.append('<g stroke="currentColor" stroke-width="1.1" fill="none" opacity=".55">')

        def edges(n):
            x, y = pos[id(n)]
            for k in n[1]:
                kx, ky = pos[id(k)]
                o.append(f'<line x1="{ox+x:.1f}" y1="{34+y*ROW+11:.1f}" x2="{ox+kx:.1f}" y2="{34+ky*ROW-11:.1f}"/>')
                edges(k)

        edges(tree)
        o.append('</g>')

        def nodes(n):
            x, y = pos[id(n)]
            w = BOXW[n[0]]
            o.append(f'<rect x="{ox+x-w/2:.1f}" y="{34+y*ROW-11:.1f}" width="{w}" height="22" rx="4"'
                     ' fill="var(--paper)" stroke="currentColor" stroke-width="1"/>')
            fam = 'ui-monospace,Menlo,monospace' if n[0] == 'id' else 'Georgia,serif'
            style = 'normal' if n[0] == 'id' else 'italic'
            o.append(f'<text x="{ox+x:.1f}" y="{34+y*ROW+4.5:.1f}" text-anchor="middle" fill="currentColor"'
                     f' font-family="{fam}" font-size="12.5" font-style="{style}">{n[0]}</text>')
            for k in n[1]:
                nodes(k)

        nodes(tree)
        o.append(f'<text x="{ox+width(tree)/2:.1f}" y="192" text-anchor="middle" fill="currentColor"'
                 ' font-family="Georgia,serif" font-size="11.5" font-style="italic">' + caption + '</text>')

    o.append('</svg>')
    return '\n'.join(o)


open(OUT / 'tree-ambiguous.svg', 'w').write(svg_ambiguous())

print('wrote', *(p.name for p in sorted(OUT.glob('*.svg'))))
