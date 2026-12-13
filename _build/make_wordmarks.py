"""Draw the FYSA and FYTA wordmarks as SVGs that match the FYPA wordmark.

The FYPA wordmark (assets/fypa-wordmark.png, 997 x 253) is the reference. Its
F, Y and A were measured from the PNG; S and T are drawn in the same style
(47 px strokes, square inner corners, 47 px outer radius on the curved letters)
in the space P takes, so all three words share one canvas: the same size,
the same letter positions, and only the third letter differs.

    python make_wordmarks.py      # writes assets/fysa-wordmark*.svg, fyta-wordmark*.svg
"""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
W, H = 997, 253
INK = {"": "#000", "-dark": "#E6E6E6"}   # light and dark variants, as the FYPA PNGs

TOP, BOT = 7.75, 243.83          # cap height
BAR = 47.67                      # horizontal stroke
R = 47                           # outer corner radius on curved letters
X3, X3R = 499.95, 732.01         # third letter's box (where FYPA's P sits)
X4, X4R = 756.02, 988.08         # A's box

F = (f"M7.79,{TOP} H221.78 V55.42 H54.87 V101.83 H189.38 V149.68 H54.87 V{BOT} H7.79 Z")
Y = (f"M221.25,{TOP} H276.23 L351.83,104.23 L426.85,{TOP} H482.61 L375.34,155.85 "
     f"V{BOT} H328.51 V155.6 Z")
A = (f"M{X4},{BOT} V{TOP + R} A{R},{R} 0 0 1 {X4 + R},{TOP} H{X4R - R} "
     f"A{R},{R} 0 0 1 {X4R},{TOP + R} V{BOT} H941 V166.25 H802.46 V{BOT} Z "
     f"M802.46,55.42 H941 V118.94 H802.46 Z")

STEM = 46.48                     # vertical stroke (FYPA's P stem)
MID_T, MID_B = 101.83, 149.68    # middle bar, as F's
S = (f"M{X3R},{TOP} V55.42 H{X3 + STEM} V{MID_T} H{X3R - R} "
     f"A{R},{R} 0 0 1 {X3R},{MID_T + R} V{BOT - R} A{R},{R} 0 0 1 {X3R - R},{BOT} "
     f"H{X3} V{BOT - BAR:.2f} H{X3R - STEM:.2f} V{MID_B} H{X3 + R} "
     f"A{R},{R} 0 0 1 {X3},{MID_B - R} V{TOP + R} A{R},{R} 0 0 1 {X3 + R},{TOP} Z")

T_STEM = 46.83                   # as Y's stem
tc = (X3 + X3R) / 2
T = (f"M{X3},{TOP} H{X3R} V55.42 H{tc + T_STEM / 2:.2f} V{BOT} H{tc - T_STEM / 2:.2f} "
     f"V55.42 H{X3} Z")


def svg(name, third, ink):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<title>{name}</title><path fill="{ink}" fill-rule="evenodd" d="{F} {Y} {third} {A}"/></svg>\n')


if __name__ == "__main__":
    for name, third in (("FYSA", S), ("FYTA", T)):
        for suffix, ink in INK.items():
            out = ASSETS / f"{name.lower()}-wordmark{suffix}.svg"
            out.write_text(svg(name, third, ink), encoding="utf-8")
            print("wrote", out.name)
