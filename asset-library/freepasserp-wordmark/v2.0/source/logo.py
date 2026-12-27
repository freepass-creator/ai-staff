"""한 굵기 BI. python source/logo.py → 위 폴더의 SVG 세 개(shapely·numpy 필요). 세로획 172, 가로획 156(획이 다섯 층인 알·컴은 142~150). 영문도 화면에서 세로 172, 가로 153, e·a 가운데 137."""
import sys; from pathlib import Path; HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from pen import *; import shapes
H = str(HERE.parent) + '/'; V = 172; NAVY, GRAY = '#1B2A4A', '#A6B3C7'
def curve(d): return Polygon(walk(d))
def ring(x0, y0, x1, y1, sx, sy, k=.70):   # ㅇ: 옆 sx, 위아래 sy
    f = lambda a, b, c, d: curve(oval(a, b, c, d, (c - a) / 2, (d - b) / 2 * .97, k)); return f(x0, y0, x1, y1).difference(f(x0 + sx, y0 + sy, x1 - sx, y1 - sy))
def ph(x0, x1, a, d, xt, yt):   # ㅍ
    return [box(x0, 50, x1, 50 + W), box(a, 50, a + V, 800), box(d, 50, d + V, 800), curve(f'M{x0 - 8} {880 - W} L{d + V} {880 - W} L{xt} {yt + V - W} L{xt + 14} {yt + 168} C{xt - 60} {yt + 181} {xt - 150} 880 {a + V} 880 L{x0 - 4} 880')]
W = 156   # 가로획: 세로획 172 의 91%. 착한거래체 85~91%, G마켓 산스 93%
KO = {
 '프': [box(81, 46, 913, 46 + W), box(233, 46, 405, 600), box(589, 46, 761, 600), box(81, 645 - W, 913, 645), box(0, 782, 994, 782 + W)],
 '리': [curve('M0 50 L549 50 L549 545 L172 545 L172 739 C330 739 490 732 614 712 L628 866 C500 887 330 895 172 895 L0 895 L0 389 L377 389 L377 206 L0 206'), box(704, 0, 704 + V, 1000)],
 '패': [*ph(12, 532, 64, 300, 526, 690), box(574, 13, 746, 980), box(801, 0, 973, 1000), box(700, 358, 850, 358 + W)],
 '스': [stroke('M514 30 C510 235 350 460 56 558', V), stroke('M452 280 L926 566', V), box(0, 782, 994, 782 + W)],
 '이': [ring(0, 29, 605, 904, V, W), box(717, 0, 717 + V, 1000)],
 '알': [ring(18, 5, 583, 456, 164, 142), box(702, 3, 874, 456), box(800, 146, 1005, 294), box(130, 490, 874, 636), box(702, 490, 874, 818), box(130, 672, 874, 818), box(130, 672, 302, 1000), box(130, 854, 895, 1000)],
 '피': [*ph(17, 637, 95, 386, 660, 672), box(719, 0, 891, 1000)],
 '닷': [curve('M0 31 L550 31 L550 187 L172 187 L172 390 C330 390 480 384 600 364 L616 518 C490 538 330 546 172 546 L0 546'), box(668, 0, 840, 648), box(800, 203, 972, 203 + W), stroke('M500 576 C494 755 330 875 80 920', 166), stroke('M440 757 L892 926', 166)],
 '컴': [curve('M20 32 L592 32 C592 100 592 160 584 211 L722 211 L722 0 L894 0 L894 546 L722 546 L722 362 L518 362 C415 486 250 555 34 572 L4 426 C130 408 230 385 308 350 L12 356 L12 212 L410 211 L416 177 L20 177'), box(126, 580, 894, 1000).difference(box(298, 730, 722, 850))]}
def en(T):
    h = T / 2; t, b = 84 + h, 257 - h; m = (t + b) / 2; RX, RY, Q = 75 - h, m - t, .71; s = lambda d: stroke(d, T); r = m - t
    K = lambda x0, y0, x1, y1, k=Q, up=False: (f'C{x0 + (x1 - x0) * k} {y0} {x1} {y1 - (y1 - y0) * k} {x1} {y1}' if not up else f'C{x0} {y0 + (y1 - y0) * k} {x1 - (x1 - x0) * k} {y1} {x1} {y1}')
    stem = lambda x, y0=88, y1=254: box(x - h, y0, x + h, y1); oL = f'{K(h + RX, t, h, m)}{K(h, m, h + RX, b, up=True)}'; e1 = 143 - h; q = r / 2; sh = lambda x, z: f'M{x} {t + 60}C{x + 12} {t + 32} {x + 30} {t} {z} {t}'
    return {
 'f': [s(f'M{24 + h} 254 L{24 + h} 82{K(24 + h, 82, 90, 24 + h, .68, True)}C98 {24 + h} 104 {24.6 + h} 113 {26 + h}'), box(0, 88, 104, 88 + T)],
 'r': [stem(h), s(sh(h, 88) + f'L97 {t}')],
 'e': [s(f'M{h} {m} L{e1 - 40} {m}{K(e1 - 40, m, e1, m - q, .64)}{K(e1, m - q, e1 - 46, t, .64, True)}L{h + RX} {t}{oL}C99 {b} 118 {b - 2.5} 136 {b - 8.5}')],
 'p': [stem(h, y1=318), s(sh(h, 71) + K(71, t, 147 - h, m) + K(147 - h, m, 71, b, up=True) + f'C{h + 28} {b} {h + 14} {b - 20} {h} {b - 42}')],
 'a': [stem(138 - h, 170), s(f'M10 {t + 8.5}C28 {t + 2.5} 46 {t} 66 {t}{K(66, t, 138 - h, t + 58, .69)}L{138 - h} 200'), s(f'M{138 - h} {m} L{h + 42} {m}{K(h + 42, m, h, m + q, .64)}{K(h, m + q, h + 40, b, .64, True)}C82 {b} 98 {b - 4} {138 - h} {b - 14}')],
 's': [s(f'M128 {t + 8.5}C110 {t + 2.5} 90 {t} 70 {t}{K(70, t, h + 1, t + 30, .64)}C{h + 1} {t + 48} {h + 12} {t + 55} {h + 36} {m - 3.5}L{99 - h} {m + 3.5}C{123 - h} {b - 55} {134 - h} {b - 48} {134 - h} {b - 30}{K(134 - h, b - 30, 65, b, .64, True)}C45 {b} 25 {b - 2.5} 7 {b - 8.5}')],
 'c': [s(f'M130 {t + 8.5}C114 {t + 2.5} 98 {t} 82 {t}L{h + RX} {t}{oL}L82 {b}C98 {b} 114 {b - 2.5} 130 {b - 8.5}')],
 'o': [s(f'M75 {t}{oL}{K(75, b, 150 - h, m)}{K(150 - h, m, 75, t, up=True)}')],
 'm': [stem(h), stem(113, 150), stem(226 - h, 150), *[s(sh(x, x + 47) + K(x + 47, t, y, t + 52, .68) + f'L{y} 200') for x, y in ((h, 113), (113, 226 - h))]]}
KERN = [np.float64(-2.72), np.float64(-2.38), np.float64(-1.32), np.float64(1.36), np.float64(0.73), np.float64(-1.7), np.float64(-0.58), np.float64(0.36), np.float64(1.41), np.float64(-1.92), np.float64(2.12), np.float64(-2.12), np.float64(3.07), np.float64(3.69)]   # 글자 사이 빈 면적을 같게 (gaps.py 로 잰 값)
AT = [71, 197.4, 306.9, 472, 644, 811.2, 977, 1132, 1288.5, 1460.5, 1578.4, 1737.5, 1832.2, 1981.6, 2159.9]; STONE = 'M 159,44 Q 169,42 174,50 L 211,110 Q 215,117 211,127 L 182,199 Q 179,206 169,207 L 81,210 Q 73,210 69,201 L 44,138 Q 41,131 47,125 L 109,59 Q 113,55 120,53 Z'
if __name__ == '__main__':
    x = 0; ko = ''; bad = 0
    def put(g, r, e, long):
        global bad; d, u = outline(g, r, e, long); C = [walk(c.replace('Z', ''), 14) for c in d.split('Z') if c]; bad = max(bad, *[min(Polygon(c).exterior.hausdorff_distance(q) for g in getattr(u, 'geoms', [u]) for q in (g.exterior, *g.interiors)) / (1 if e > .1 else .25) for c in C]); return d, u, d.count('C') + d.count('L')
    N = 0
    for i, ch in enumerate('프리패스이알피닷컴'): d, u, n = put(KO[ch], 0, .3, 26); N += n; a, _, z, _ = u.bounds; ko += f'<path fill="{NAVY if i < 4 else GRAY}" fill-rule="evenodd" transform="translate({x - a:.1f} 0)" d="{d}"/>'; x += z - a + 78
    w = x - 78; f = w / 2314.9; T = V / f; G = {**en(T), **{c: shapes.glyph(c) for c in shapes.D}}; D = {}; body = ''
    for ch in 'freaspcom': D[ch] = put(G[ch], 0, .075, 6.5)
    W0 = dict(f=115, r=98, e=143, p=147, a=138, s=136, c=138, o=150, m=226); wd = lambda c: D[c][1].bounds[2] - D[c][1].bounds[0]; name = 'freepasserp.com'; at = [AT[0]]
    for i in range(14): c = name[i]; at.append(at[-1] + AT[i + 1] - AT[i] + (0 if c == '.' else wd(c) - W0[c]))
    k = (2314.9 + 71 - wd('m') - at[-1]) / 14; at = [x + k * i + sum(KERN[:i]) for i, x in enumerate(at)]
    for i, ch in enumerate('freepasserp.com'):
        c = NAVY if i < 8 else GRAY; z = T * 1.2 / 171
        body += f'<path fill="{c}" d="{STONE}" transform="translate({at[i]:.2f} {254 - 210 * z:.2f}) scale({z:.4f})"/>' if ch == '.' else f'<path fill="{c}" fill-rule="evenodd" transform="translate({at[i] - D[ch][1].bounds[0]:.2f} 0)" d="{D[ch][0]}"/>'
    print('길이', round(w), '영문 펜', round(T, 1), '한글 단위', round(T * f), '곡선·직선 수', N, sum(v[2] for v in D.values()), '곡선 맞춤 최대 오차(한글 단위, 글자 높이 1000)', round(bad, 2))
    y0 = 25.5; E = lambda y: f'<g transform="translate({-71 * f:.2f} {y - y0 * f:.2f}) scale({f:.5f})">{body}</g>'; svg = lambda t, h, n: f'<svg xmlns="http://www.w3.org/2000/svg" role="img" width="{w:.1f}" height="{h:.1f}" viewBox="0 0 {w:.1f} {h:.1f}"><title>{n}</title>{t}</svg>\n'
    K_, N_, T_ = svg(ko, 1000, '프리패스이알피닷컴'), svg(E(0), (318 - y0) * f, 'freepasserp.com'), svg(ko + E(1230), 1230 + (318 - y0) * f, '프리패스이알피닷컴 freepasserp.com')
    for n, t in (('freepasserp-ko', K_), ('freepasserp-en', N_), ('freepasserp-ko-en-stacked', T_)): open(H + n + '.svg', 'w', encoding='utf8', newline='\n').write(t)
