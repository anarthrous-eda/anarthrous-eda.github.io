"""Build the Copperhead tool pages.

    python _build/build.py            # the live pages: index.html, fypa/, fysa/, fyta/ (design B)
    python _build/build.py --images   # ...and refresh assets/tools/ from mockups/img
    python _build/build.py --mockups  # the design mockups (A, B, C) into mockups/

Copy lives in content.py. Imagery: make_images.py renders the illustrative
figures into mockups/img (with copies of the real screenshots); --images
converts the ones the live pages use to WebP in assets/tools/.
The folder starts with an underscore so GitHub Pages does not publish it.
"""
import os
import re
import sys

from content import ORDER, TOOLS
import transient_player

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
OUT = os.path.join(REPO, "mockups")
SITE = False   # True while building the live pages


def tool_href(d, k):
    return f"../{k}/" if SITE else f"{d}-{k}.html"

DIRS = {
    "a": ("Field", "Dark and cinematic: product imagery glowing out of the dark, big proof numbers.",
          "ansys.synopsys.com (HFSS)"),
    "b": ("Datasheet", "Technical: numbered sections, figure captions, specs and tables up front. Light and dark themes (toggle, top right).",
          "jitx.com"),
    "c": ("Spectrum", "Bold and colourful: each tool's own colour ramp as the brand, a bento grid of images.",
          "circuitmind.io"),
}

GH_SVG = ('<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 '
          '6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15'
          '-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87'
          '.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 '
          '2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 '
          '2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')
ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9M8.5 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'


# ------------------------------------------------------------------ shared bits
def lighten(hex_, light=0.70, min_sat=0.45):
    """The same hue, lifted to a given HSL lightness (and kept saturated) for text on dark."""
    import colorsys
    h = hex_.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hue, _, sat = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(hue, light, max(sat, min_sat))
    return "#" + "".join(f"{round(c * 255):02x}" for c in (r, g, b))


def style_vars(t):
    r = t["ramp"]
    r4 = [r[0], r[1], r[-2], r[-1]]
    return (f'--accent:{t["accent"]};--accent-hi:{lighten(t["accent"])};--bright:{t["bright"]};'
            + "".join(f"--r{i + 1}:{c};" for i, c in enumerate(r4))
            + f'--ramp:linear-gradient(90deg,{",".join(r)});'
            + f'--ramp-text:linear-gradient(90deg,{",".join(r[1:])});')


def tag(kind):
    return ('<span class="tag real">Real capture</span>' if kind == "real"
            else '<span class="tag ill">Illustrative</span>')


def code_html(t):
    lines = []
    for cmd, arg in t["code"]:
        if cmd.startswith("#"):
            lines.append(f'<span class="c">{cmd}</span>')
        else:
            lines.append(f'<span class="p">&gt;</span> <span class="k">{cmd}</span> {arg}')
    return f'<pre class="code"><code>{chr(10).join(lines)}</code></pre>'


def visual(p, t):
    if p.get("html"):
        return f'<div class="widget">{p["html"]}</div>'
    if p.get("code"):
        return f'<div class="widget">{code_html(t)}</div>'
    return f'<img src="{p["img"]}" alt="{p["cap"]}" loading="lazy">'


def compare_html(t, before="Before", after="After", low_alt="Before", high_alt="After",
                 *, label="Compare before and after"):
    c = t["compare"]
    pos = c.get("pos", 50)
    return f'''<div class="ba" style="--pos:{pos}%">
  <img src="{c["after"]}" alt="{high_alt}" draggable="false">
  <div class="ba-before"><img src="{c["before"]}" alt="{low_alt}" draggable="false"></div>
  <span class="ba-tag l">{before}</span><span class="ba-tag r">{after}</span>
  <div class="ba-handle" aria-hidden="true"><span></span></div>
  <input type="range" min="0" max="100" value="{pos}" aria-label="{label}">
</div>'''


def status_pill(t):
    label, cls = t["status"]
    return f'<span class="pill {cls}">{label}</span>'


def version_pill(t):
    """Latest-release pill for a released tool, filled in by RELEASE_JS."""
    if t["status"][1] != "released":
        return ""
    return f'<a class="pill version" data-repo="anarthrous-eda/{t["name"]}" hidden></a>'


def headline(t, em_cls="grad"):
    a, em, b = t["head_a"], t["head_em"], t["head_b"]
    return f'{a} <span class="{em_cls}">{em}</span>{" " + b if b else ""}'


def mockbar(d, key):
    dirs = " ".join(
        f'<a href="{x}-{key}.html"{" aria-current=page" if x == d else ""}>{x.upper()} &middot; {DIRS[x][0]}</a>'
        for x in DIRS)
    tools = " ".join(
        f'<a href="{d}-{k}.html"{" aria-current=page" if k == key else ""}>{TOOLS[k]["name"]}</a>' for k in ORDER)
    return f'<nav class="mockbar" aria-label="Mockup switcher"><a href="index.html">&larr; All mockups</a><i></i>{dirs}<i></i>{tools}</nav>'


COMPARE_CSS = r"""/* before / after */
.ba{position:relative;overflow:hidden;user-select:none;line-height:0;border-radius:inherit}
.ba>img,.ba-before img{display:block;width:100%;height:auto}
.ba-before{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--pos)) 0 0)}
.ba-before img{width:100%;height:100%}
.ba-handle{position:absolute;top:0;bottom:0;left:var(--pos);width:2px;margin-left:-1px;background:#fff;box-shadow:0 0 0 1px rgba(0,0,0,.3);pointer-events:none}
.ba-handle span{position:absolute;top:50%;left:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#fff;box-shadow:0 4px 18px rgba(0,0,0,.4)}
.ba-handle span::before{content:"\2039\00a0\203A";position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:700 20px/1 system-ui;color:#111}
.ba input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.ba-tag{position:absolute;bottom:14px;font:600 12px/1 Inter,"Segoe UI",system-ui;letter-spacing:.08em;text-transform:uppercase;padding:7px 10px;border-radius:6px;background:rgba(0,0,0,.6);color:#fff;pointer-events:none}
.ba-tag.l{left:14px}.ba-tag.r{right:14px}
"""

SHARED_CSS = r"""
*{box-sizing:border-box}
img{max-width:100%}
.tag{position:absolute;top:12px;right:12px;z-index:2;font:600 11px/1 Inter,"Segoe UI",system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:6px 9px;border-radius:999px;backdrop-filter:blur(6px)}
.tag.real{background:rgba(22,120,70,.85);color:#fff}
.tag.ill{background:rgba(20,22,28,.75);color:#e6e6e6;border:1px solid rgba(255,255,255,.18)}
""" + COMPARE_CSS + r"""/* small HTML visuals */
.widget{width:100%;padding:26px;font:14px/1.45 Inter,"Segoe UI",system-ui,sans-serif;color:var(--w-ink,#e6e6e6)}
.w-head{display:flex;justify-content:space-between;gap:12px;font-size:12.5px;letter-spacing:.04em;color:var(--w-muted,#9aa3af);margin-bottom:14px;text-transform:uppercase}
.w-head span:first-child{color:var(--w-ink,#e6e6e6);font-weight:700}
.w-cap table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
.w-cap th{text-align:left;font-weight:600;color:var(--w-muted,#9aa3af);font-size:12px;padding:0 8px 8px 0;border-bottom:1px solid var(--w-line,rgba(255,255,255,.12))}
.w-cap td{padding:10px 8px 10px 0;border-bottom:1px solid var(--w-line,rgba(255,255,255,.08));white-space:nowrap}
.st{display:inline-block;font-weight:650;font-size:12.5px;padding:3px 9px;border-radius:999px}
.st.good{background:rgba(60,170,100,.18);color:var(--w-good,#7fe0a8)}
.st.warn{background:rgba(240,170,60,.18);color:var(--w-warn,#f3c46b)}
.st.bad{background:rgba(235,80,80,.18);color:var(--w-bad,#ff8f8f)}
.w-bars{display:grid;gap:14px}
.w-bar{display:grid;grid-template-columns:1fr auto;gap:6px 12px;align-items:center}
.w-bar span{color:var(--w-ink,#e6e6e6)}
.w-bar b{font-variant-numeric:tabular-nums;color:var(--w-ink,#e6e6e6)}
.w-bar i{grid-column:1/-1;height:10px;border-radius:999px;background:var(--w-line,rgba(255,255,255,.08));position:relative;overflow:hidden}
.w-bar i::after{content:"";position:absolute;inset:0 auto 0 0;width:var(--v);border-radius:999px;background:var(--bright)}
.w-total{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:18px;padding-top:14px;border-top:1px solid var(--w-line,rgba(255,255,255,.12));font-weight:650}
.w-hot .w-sum{margin:0 0 12px;color:var(--w-muted,#9aa3af)}
.w-hot ul{list-style:none;margin:0;padding:0}
.w-hot li{display:grid;grid-template-columns:60px 1fr auto;gap:10px;align-items:center;padding:9px 0;border-bottom:1px solid var(--w-line,rgba(255,255,255,.08));font-variant-numeric:tabular-nums}
.w-hot li span:first-child{font-weight:700}
.code{margin:0;padding:22px 24px;border-radius:12px;background:#0b0d11;color:#d7dce3;font:13.5px/1.75 "JetBrains Mono","Cascadia Code",Consolas,ui-monospace,monospace;overflow-x:auto;border:1px solid rgba(255,255,255,.08);white-space:pre}
.code .c{color:#6f7884}.code .p{color:var(--bright)}.code .k{color:#fff;font-weight:600}
/* mockup switcher */
.mockbar{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:100;display:flex;align-items:center;gap:4px;padding:6px;border-radius:12px;background:rgba(16,18,22,.92);backdrop-filter:blur(10px);box-shadow:0 10px 40px rgba(0,0,0,.35);border:1px solid rgba(255,255,255,.12);font:600 12.5px/1 Inter,"Segoe UI",system-ui,sans-serif;white-space:nowrap;max-width:calc(100vw - 24px);overflow-x:auto}
.mockbar a{color:#aab2bd;text-decoration:none;padding:8px 10px;border-radius:8px}
.mockbar a:hover{color:#fff;background:rgba(255,255,255,.08)}
.mockbar a[aria-current]{color:#111;background:#fff}
.mockbar i{width:1px;height:18px;background:rgba(255,255,255,.15);margin:0 4px}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

SHARED_JS = r"""
document.querySelectorAll('.ba').forEach(function (ba) {
  var r = ba.querySelector('input');
  var set = function () { ba.style.setProperty('--pos', r.value + '%'); };
  r.addEventListener('input', set); set();
});
document.querySelectorAll('[data-tabs]').forEach(function (root) {
  var tabs = root.querySelectorAll('[role=tab]'), panels = root.querySelectorAll('[role=tabpanel]');
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () {
      tabs.forEach(function (x, j) { x.setAttribute('aria-selected', i === j); panels[j].hidden = i !== j; });
    });
  });
});
"""


def page(d, key, title, css, body, color_scheme, head=""):
    t = TOOLS[key]
    return f'''<!doctype html>
<html lang="en-GB" style="{style_vars(t)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{f'{t["name"]} {t["role"]} &middot; Copperhead PCB Analysis Suite' if SITE else f'{t["name"]} {t["role"]} &middot; mockup {d.upper()} ({DIRS[d][0]})'}</title>
<meta name="description" content="{re.sub(r"<[^>]+>", "", t["lede"])}">
{"" if head else f'<meta name="color-scheme" content="{color_scheme}">'}
<link rel="icon" href="{t["icon"]}" type="image/svg+xml">{head}
<style>{SHARED_CSS}{css}</style>
</head>
<body>
{body}
{"" if SITE else mockbar(d, key)}
<script>{SHARED_JS}</script>
</body>
</html>
'''


def suite_cards(d, key, cls="suite"):
    out = []
    for k in ORDER:
        s = TOOLS[k]
        cur = ' aria-current="page"' if k == key else ""
        out.append(f'''<a class="{cls}-card" href="{tool_href(d, k)}"{cur} style="{style_vars(s)}">
  <img class="m" src="{s["mark"]}" alt=""><span><b>{s["name"]}</b> {s["role"]}</span>{status_pill(s)}</a>''')
    return "\n".join(out)


# ======================================================================== A
A_CSS = r"""
:root{--bg:#07080b;--card:#0e1116;--ink:#eef1f5;--muted:#9aa3af;--line:rgba(255,255,255,.09);--w-ink:#e6e6e6;--w-muted:#9aa3af}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,"Segoe UI",system-ui,sans-serif;-webkit-font-smoothing:antialiased;padding-bottom:80px}
a{color:inherit}
.nav{position:sticky;top:0;z-index:20;background:rgba(7,8,11,.72);backdrop-filter:blur(16px);border-bottom:1px solid var(--line)}
.nav .in{max-width:1240px;margin:auto;display:flex;align-items:center;gap:22px;padding:12px 28px}
.brand{display:flex;gap:10px;align-items:center;font-weight:700;text-decoration:none;font-size:15px}
.brand img{height:20px}
.tools{display:flex;gap:4px;margin-left:12px}
.tools a{color:var(--muted);text-decoration:none;font-weight:600;font-size:14px;padding:7px 12px;border-radius:8px}
.tools a:hover{color:var(--ink)}
.tools a[aria-current]{color:var(--ink);background:rgba(255,255,255,.08)}
.sp{flex:1}
.btn{display:inline-flex;align-items:center;gap:9px;padding:13px 22px;border-radius:11px;font-weight:650;text-decoration:none;font-size:15px;transition:transform .15s ease,background .15s}
.btn svg{width:17px;height:17px}
.btn:hover{transform:translateY(-1px)}
.btn.primary{background:var(--ink);color:#07080b}
.btn.ghost{border:1px solid rgba(255,255,255,.22);color:var(--ink)}
.btn.ghost:hover{background:rgba(255,255,255,.06)}
.btn.sm{padding:8px 14px;font-size:13.5px;border-radius:9px}
.hero{position:relative;padding:92px 28px 0;text-align:center;overflow:hidden}
.hero::before{content:"";position:absolute;left:-10%;right:-10%;bottom:-6%;height:62%;background:radial-gradient(46% 55% at 30% 70%,var(--r2),transparent 70%),radial-gradient(40% 55% at 70% 65%,var(--r3),transparent 70%);filter:blur(70px);opacity:.42;pointer-events:none}
.eyebrow{position:relative;display:inline-flex;gap:10px;align-items:center;padding:6px 14px 6px 6px;border:1px solid var(--line);border-radius:999px;font-size:13.5px;color:var(--muted);background:rgba(255,255,255,.03)}
.eyebrow img{width:28px;height:28px}
.eyebrow b{color:var(--ink)}
.pill{font-size:12px;font-weight:650;padding:3px 9px;border-radius:999px;background:rgba(255,255,255,.08);color:var(--muted)}
.pill.released{background:rgba(70,180,110,.16);color:#8fe0ae}
.pill.pre{background:rgba(240,160,70,.16);color:#f5bf7c}
.pill.early{background:rgba(140,160,255,.14);color:#b5c3ff}
h1{position:relative;font-size:clamp(44px,7.2vw,92px);line-height:1;letter-spacing:-.04em;margin:26px auto 24px;max-width:15ch;font-weight:760}
.grad{background:var(--ramp-text);-webkit-background-clip:text;background-clip:text;color:transparent}
.lede{position:relative;max-width:690px;margin:0 auto;color:var(--muted);font-size:19px}
.ctas{position:relative;display:flex;gap:12px;justify-content:center;margin:34px 0 16px;flex-wrap:wrap}
.formats{position:relative;font-size:13.5px;color:var(--muted)}
.formats b{color:var(--ink);font-weight:600;margin:0 6px}
.stage{position:relative;perspective:1800px;max-width:1180px;margin:66px auto 0}
.screen{position:relative;transform:rotateX(12deg);transform-origin:50% 0;border-radius:14px;border:1px solid rgba(255,255,255,.16);overflow:hidden;background:#1e1e1e;box-shadow:0 50px 140px -30px var(--r2),0 0 0 1px rgba(0,0,0,.6)}
.chrome{height:34px;display:flex;align-items:center;gap:7px;padding:0 14px;background:#262626;border-bottom:1px solid #383838;font-size:12px;color:#9a9a9a}
.chrome i{width:11px;height:11px;border-radius:50%;background:#4a4a4a}
.chrome span{margin-left:10px}
.screen>img{display:block;width:100%}
.stage::after{content:"";position:absolute;left:-2px;right:-2px;bottom:-2px;height:45%;background:linear-gradient(transparent,var(--bg) 92%);pointer-events:none}
.stats{position:relative;z-index:2;max-width:1180px;margin:-40px auto 0;padding:0 28px;display:grid;grid-template-columns:repeat(4,1fr)}
.stat{padding:26px 26px 6px;border-left:1px solid var(--line)}
.stat:first-child{border-left:0}
.stat b{display:inline-block;font-size:46px;letter-spacing:-.035em;font-weight:720;font-variant-numeric:tabular-nums;line-height:1.1}
.stat:nth-child(odd) b{background:var(--ramp-text);-webkit-background-clip:text;background-clip:text;color:transparent}
.stat span{display:block;color:var(--muted);font-size:14px}
.statnote{grid-column:1/-1;color:#6d7580;font-size:13px;padding:18px 26px 0}
.sec{max-width:1180px;margin:0 auto;padding:120px 28px 0}
.kicker{font-size:12.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--bright);font-weight:700}
h2{font-size:clamp(32px,4.4vw,56px);letter-spacing:-.035em;line-height:1.05;margin:14px 0 18px;max-width:19ch;font-weight:720}
h3{font-size:26px;letter-spacing:-.02em;line-height:1.15;margin:10px 0 12px}
.intro{color:var(--muted);font-size:18px;max-width:640px;margin:0}
.explorer{display:grid;grid-template-columns:340px 1fr;gap:26px;margin-top:50px;align-items:start}
.tablist{display:flex;flex-direction:column;gap:4px;position:sticky;top:90px}
.tab{all:unset;box-sizing:border-box;cursor:pointer;padding:15px 18px;border-radius:12px;border:1px solid transparent;display:block;transition:background .15s}
.tab:hover{background:rgba(255,255,255,.03)}
.tab:focus-visible{outline:2px solid var(--bright)}
.tab small{display:block;color:var(--bright);font-size:11.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.tab b{display:block;font-size:16.5px;font-weight:650;margin-top:3px}
.tab[aria-selected=true]{background:var(--card);border-color:var(--line);box-shadow:inset 3px 0 0 var(--bright)}
.panel{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden}
.panel figure{position:relative;margin:0;background:#111318;display:flex;align-items:center;justify-content:center;min-height:420px;max-height:560px;overflow:hidden;border-bottom:1px solid var(--line)}
.panel figure img{display:block;width:100%;max-height:560px;object-fit:contain}
.panel figure .widget{max-width:620px}
.panel .body{padding:26px 30px 30px;display:grid;grid-template-columns:1.1fr 1fr;gap:28px}
.panel .body p{margin:0;color:var(--muted)}
.panel .body h3{margin-top:0}
.ticks{list-style:none;margin:0;padding:0;display:grid;gap:10px;font-size:15px}
.ticks li{position:relative;padding-left:26px}
.ticks li::before{content:"";position:absolute;left:0;top:7px;width:14px;height:8px;border-left:2px solid var(--bright);border-bottom:2px solid var(--bright);transform:rotate(-45deg)}
.row{display:grid;grid-template-columns:1fr 1.3fr;gap:64px;align-items:center}
.row.flip>:first-child{order:2}
.row p{color:var(--muted);font-size:17px}
.frame{position:relative;border-radius:16px;overflow:hidden;border:1px solid var(--line);background:#111318;box-shadow:0 30px 90px -40px var(--r3)}
.frame>img{display:block;width:100%}
.cap{color:#6d7580;font-size:13px;margin-top:12px}
.proof{display:grid;grid-template-columns:1.35fr 1fr;gap:48px;align-items:start;margin-top:44px}
.proof.solo{grid-template-columns:1fr}
table.v{width:100%;border-collapse:collapse;font-size:14.5px;font-variant-numeric:tabular-nums}
table.v th{text-align:left;color:var(--muted);font-weight:600;font-size:12.5px;letter-spacing:.04em;text-transform:uppercase;padding:0 12px 12px 0;border-bottom:1px solid var(--line)}
table.v td{padding:13px 12px 13px 0;border-bottom:1px solid var(--line)}
table.v td:last-child{color:var(--bright);font-weight:650}
table.v td:nth-child(n+3){white-space:nowrap}
.limits{margin-top:28px;padding:22px 24px;border:1px solid var(--line);border-radius:14px;background:rgba(255,255,255,.02)}
.limits b{display:block;margin-bottom:8px}
.limits ul{margin:0;padding-left:18px;color:var(--muted);font-size:14.5px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:44px}
.step{padding:28px;border:1px solid var(--line);border-radius:16px;background:var(--card)}
.step b{display:inline-block;font-size:56px;line-height:1;font-weight:760;letter-spacing:-.04em;background:var(--ramp-text);-webkit-background-clip:text;background-clip:text;color:transparent;margin-bottom:18px}
.step h3{font-size:20px;margin:0 0 6px}
.step p{margin:0;color:var(--muted);font-size:15px}
.cli{margin-top:20px}
.suite{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:40px}
.suite-card{display:flex;align-items:center;gap:14px;padding:18px 20px;border:1px solid var(--line);border-radius:14px;text-decoration:none;background:var(--card)}
.suite-card .m{width:44px;height:44px;object-fit:contain}
.suite-card span:not(.pill){flex:1;color:var(--muted);font-size:14.5px}
.suite-card b{color:var(--ink);font-size:16px;margin-right:4px}
.suite-card[aria-current]{border-color:var(--bright)}
.cta{position:relative;margin:130px auto 0;max-width:1180px;padding:0 28px}
.cta .in{position:relative;overflow:hidden;border-radius:24px;padding:80px 40px;text-align:center;border:1px solid var(--line);background:#0b0d11}
.cta .in::before{content:"";position:absolute;inset:-40%;background:radial-gradient(30% 40% at 30% 60%,var(--r1),transparent 70%),radial-gradient(30% 40% at 70% 40%,var(--r3),transparent 70%);filter:blur(60px);opacity:.38}
.cta h2{position:relative;margin:0 auto 14px}
.cta p{position:relative;color:var(--muted);margin:0 auto 30px;max-width:520px}
.cta .ctas{margin-bottom:0}
footer{max-width:1180px;margin:70px auto 0;padding:26px 28px;border-top:1px solid var(--line);color:#6d7580;font-size:13.5px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer a{color:var(--muted)}
@media (max-width:900px){.explorer,.row,.proof,.panel .body{grid-template-columns:1fr}.row.flip>:first-child{order:0}.tablist{position:static;flex-direction:row;overflow-x:auto}.tab{min-width:200px}.stats{grid-template-columns:1fr 1fr}.stat:nth-child(3){border-left:0}.steps,.suite{grid-template-columns:1fr}.tools{display:none}}
"""


def build_a(key):
    t = TOOLS[key]
    hero_img, hero_alt, hero_kind, hero_title = t["hero"]
    tabs, panels = [], []
    for i, p in enumerate(t["pillars"]):
        sel = "true" if i == 0 else "false"
        tabs.append(f'<button class="tab" role="tab" aria-selected="{sel}"><small>{p["k"]}</small><b>{p["t"]}</b></button>')
        lis = "".join(f"<li>{x}</li>" for x in p["li"])
        panels.append(f'''<div class="panel" role="tabpanel"{"" if i == 0 else " hidden"}>
  <figure>{tag(p["kind"])}{visual(p, t)}</figure>
  <div class="body"><div><h3>{p["t"]}</h3><p>{p["b"]}</p></div><ul class="ticks">{lis}</ul></div>
</div>''')
    stats = "".join(f'<div class="stat"><b>{v}</b><span>{l}</span></div>' for v, l in t["stats"])
    f = t["feature"]
    vt = t["vtable"]
    thead = "".join(f"<th>{c}</th>" for c in vt["cols"])
    tbody = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in vt["rows"])
    vimg = ""
    if t["vimg"]:
        vimg = f'<div><div class="frame">{tag("real")}<img src="{t["vimg"][0]}" alt="{t["vimg"][1]}"></div><p class="cap">{t["vimg"][1]}</p></div>'
    limits = "".join(f"<li>{x}</li>" for x in t["limits"])
    steps = "".join(f'<div class="step"><b>0{i + 1}</b><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(t["steps"]))
    tools_nav = "".join(f'<a href="a-{k}.html"{" aria-current=page" if k == key else ""}>{TOOLS[k]["name"]}</a>' for k in ORDER)
    c = t["compare"]
    body = f'''
<header class="nav"><div class="in">
  <a class="brand" href="a-{key}.html"><img src="../assets/copperhead-gem.svg" alt="">Copperhead</a>
  <nav class="tools" aria-label="Tools">{tools_nav}</nav>
  <span class="sp"></span>
  <a class="btn ghost sm" href="{t["cta2"][1]}">{GH_SVG}GitHub</a>
  <a class="btn primary sm" href="{t["cta"][1]}">{t["cta"][0]}</a>
</div></header>

<section class="hero">
  <span class="eyebrow"><img src="{t["icon"]}" alt=""><b>{t["name"]}</b> {t["role"]} {status_pill(t)}</span>
  <h1>{headline(t)}</h1>
  <p class="lede">{t["lede"]}</p>
  <div class="ctas"><a class="btn primary" href="{t["cta"][1]}">{t["cta"][0]} {ARROW}</a><a class="btn ghost" href="{t["cta2"][1]}">{GH_SVG}{t["cta2"][0]}</a></div>
  <p class="formats">Reads {"".join(f"<b>{x}</b>" for x in t["formats"])}</p>
  <div class="stage"><div class="screen">{tag(hero_kind)}<div class="chrome"><i></i><i></i><i></i><span>{hero_title}</span></div><img src="{hero_img}" alt="{hero_alt}"></div></div>
</section>

<section class="stats" aria-label="Accuracy">{stats}<p class="statnote">{t["stats_note"]}</p></section>

<section class="sec">
  <span class="kicker">What it does</span>
  <h2>One tool, the whole {t["role"].split()[0].lower()} picture.</h2>
  <p class="intro">{t["expansion"]}. Pick a capability to see it.</p>
  <div class="explorer" data-tabs>
    <div class="tablist" role="tablist">{"".join(tabs)}</div>
    <div>{"".join(panels)}</div>
  </div>
</section>

<section class="sec"><div class="row">
  <div><span class="kicker">Before &amp; after</span><h2>{c["t"]}</h2><p>{c["b"]}</p></div>
  <div><div class="frame">{tag(t["compare"].get("kind", "ill"))}{compare_html(t)}</div><p class="cap">Drag the handle to compare.</p></div>
</div></section>

<section class="sec"><div class="row flip">
  <div><span class="kicker">{f["k"]}</span><h2>{f["t"]}</h2><p>{f["b"]}</p></div>
  <div><div class="frame">{tag(f["kind"])}<img src="{f["img"]}" alt="{f["cap"]}"></div><p class="cap">{f["cap"]}</p></div>
</div></section>

<section class="sec">
  <span class="kicker">Validation</span>
  <h2>Checked against the textbook, and published.</h2>
  <p class="intro">Every solver is compared with closed-form answers, and the cases are in the repository for anyone to rerun.</p>
  <div class="proof{"" if t["vimg"] else " solo"}">
    <div><table class="v"><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table>
    <div class="limits"><b>What it doesn't do (yet)</b><ul>{limits}</ul></div></div>
    {vimg}
  </div>
</section>

<section class="sec">
  <span class="kicker">How it works</span>
  <h2>From design file to answer in three steps.</h2>
  <div class="steps">{steps}</div>
  <div class="cli">{code_html(t)}</div>
</section>

<section class="sec">
  <span class="kicker">The Copperhead suite</span>
  <h2>Power, signal and thermal: one family.</h2>
  <p class="intro">Three standalone tools that read your design the same way and look and work alike.</p>
  <div class="suite">{suite_cards("a", key)}</div>
</section>

<section class="cta"><div class="in">
  <h2>Free. Open source. Yours to check.</h2>
  <p>{t["name"]} is released under the AGPL-3.0. No licence server, no seat count, no sales call.</p>
  <div class="ctas"><a class="btn primary" href="{t["cta"][1]}">{t["cta"][0]} {ARROW}</a><a class="btn ghost" href="{t["cta2"][1]}">{GH_SVG}{t["cta2"][0]}</a></div>
</div></section>

<footer><span>&copy; 2026 Anarthrous EDA &middot; Copperhead PCB Analysis Suite</span><a href="https://github.com/anarthrous-eda">github.com/anarthrous-eda</a></footer>
'''
    return page("a", key, t["name"], A_CSS, body, "dark")


# ======================================================================== B
B_CSS = r"""
:root{--tx-accent:var(--accent);--hl:color-mix(in srgb,var(--accent) 26%,transparent);--paper:#f3f2ec;--card:#fbfaf6;--ink:#121418;--muted:#575d66;--line:#d6d3c8;--mono:"JetBrains Mono","Cascadia Code",Consolas,ui-monospace,monospace;--w-ink:#e6e6e6;--w-muted:#9aa3af}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.6 Inter,"Segoe UI",system-ui,sans-serif;-webkit-font-smoothing:antialiased;padding-bottom:80px}
a{color:inherit}
.frame{max-width:1200px;margin:0 auto;border-left:1px solid var(--line);border-right:1px solid var(--line)}
.ramp{height:6px;background:var(--ramp)}
.nav{display:flex;align-items:center;gap:26px;padding:18px 32px;border-bottom:1px solid var(--line);background:var(--paper);position:sticky;top:0;z-index:20}
.nav .word{height:26px;width:auto;display:block}
.nav .home{display:flex;padding-right:18px;margin-right:-8px;border-right:1px solid var(--line)}
.nav .home img{height:22px;width:auto;display:block}
.suite-link{text-decoration:none}
.suite-link:hover{color:var(--ink)}
footer a{color:inherit}
.nav .role{font:600 12px/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);padding-left:16px;border-left:1px solid var(--line)}
.nav .sp{flex:1}
.nav a.l{font:600 12px/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;text-decoration:none;color:var(--muted)}
.nav a.l:hover{color:var(--ink)}
.btn{display:inline-flex;align-items:center;gap:9px;padding:13px 20px;font-weight:650;text-decoration:none;font-size:15px;border:1px solid var(--ink);border-radius:4px}
.btn svg{width:16px;height:16px}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}
.btn.primary:hover{filter:brightness(1.1)}
.btn.ghost:hover{background:var(--ink);color:var(--paper)}
.btn.sm{padding:8px 13px;font-size:13px}
.hero{display:grid;grid-template-columns:1.45fr 1fr;border-bottom:1px solid var(--line)}
.hero .l{padding:40px 40px 56px 32px;border-right:1px solid var(--line)}
.label{font:600 12px/1.4 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.label b{color:var(--tx-accent)}
h1{font-size:clamp(40px,5.6vw,72px);line-height:1.02;letter-spacing:-.035em;margin:22px 0 24px;font-weight:700}
h1 .hl{background:linear-gradient(transparent 64%,var(--hl) 64%)}
.lede{font-size:18.5px;color:var(--muted);max-width:620px;margin:0}
.ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px}
.spec{padding:40px 32px 40px;background:var(--card)}
.spec h2{font:600 12px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:0 0 18px}
.spec dl{margin:0;display:grid;grid-template-columns:auto 1fr;font-size:14.5px}
.spec dt,.spec dd{padding:11px 0;border-bottom:1px dashed var(--line);margin:0}
.spec dt{font:500 12.5px/1.9 var(--mono);color:var(--muted);text-transform:uppercase;letter-spacing:.05em;padding-right:20px}
.spec dd{font-weight:550}
.pill{font:600 12px/1 var(--mono);letter-spacing:.04em;padding:5px 9px;border-radius:3px;background:#e6e3d8;color:var(--muted);text-transform:uppercase}
.pill.released{background:#dcebdf;color:#2f6b46}
.pill.pre{background:#f4e3cf;color:#8a5420}
.pill.early{background:#dfe5f1;color:#34507a}
.mark-big{display:block;width:120px;height:auto;margin:0 0 30px}
/* The FYSA mark is drawn across the middle of a square canvas, leaving about
   38 px of empty canvas above and below it at this size: pull that in. */
.mark-big.fysa{width:156px;margin:-24px 0 -8px}
/* The FYTA diamond leaves about 11 px of empty canvas above and below at this size. */
.mark-big.fyta{width:132px;margin:-8px 0 18px}
.fig{margin:0;border-bottom:1px solid var(--line)}
.fig .img{position:relative;background:#16181c;line-height:0}
.fig .img>img{width:100%;display:block}
.fig .img .widget{line-height:1.45}
figcaption{display:flex;justify-content:space-between;gap:20px;padding:12px 32px;font:500 12px/1.5 var(--mono);color:var(--muted);letter-spacing:.02em}
figcaption b{color:var(--ink);font-weight:600}
.stats{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid var(--line)}
.stat{padding:30px 32px;border-right:1px solid var(--line)}
.stat:last-child{border-right:0}
.stat b{display:block;font:700 44px/1.1 Inter,"Segoe UI",system-ui,sans-serif;font-variant-numeric:tabular-nums;letter-spacing:-.035em;color:var(--tx-accent)}
.stat span{display:block;margin-top:8px;font-size:14px;color:var(--muted)}
.statnote{padding:12px 32px;border-bottom:1px solid var(--line);font:500 12px/1.5 var(--mono);color:var(--muted)}
.sec-h{display:flex;align-items:baseline;gap:18px;padding:16px 32px;border-bottom:1px solid var(--line);font:600 12.5px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase}
.sec-h span{color:var(--tx-accent)}
.sec-h i{flex:1;height:1px;background:var(--line);font-style:normal}
.feat{display:grid;grid-template-columns:1fr 1.35fr;border-bottom:1px solid var(--line)}
.feat.flip .txt{order:2;border-right:0;border-left:1px solid var(--line)}
.feat .txt{padding:46px 40px 46px 32px;border-right:1px solid var(--line)}
.feat h3{font-size:32px;line-height:1.1;letter-spacing:-.025em;margin:14px 0 14px;font-weight:680}
.feat p{color:var(--muted);margin:0 0 20px}
.feat ul{list-style:none;padding:0;margin:0;font-size:15px}
.feat li{padding:9px 0 9px 26px;border-top:1px solid var(--line);position:relative}
.feat li::before{content:"\2192";position:absolute;left:0;font-family:var(--mono);color:var(--tx-accent)}
.feat .vis{position:relative;background:#16181c;display:flex;align-items:center;justify-content:center;min-height:380px}
.feat .vis>img{display:block;width:100%;height:100%;object-fit:contain;max-height:520px}
.feat .vis .widget{max-width:560px}
.feat .vis .code{border:0;width:100%;max-width:640px}
.compare{display:grid;grid-template-columns:1fr 1.35fr;border-bottom:1px solid var(--line)}
.compare .txt{padding:46px 40px 46px 32px;border-right:1px solid var(--line)}
.compare h3{font-size:32px;line-height:1.1;letter-spacing:-.025em;margin:14px 0}
.compare p{color:var(--muted)}
.compare .vis{position:relative;background:#16181c}
.compare.flip .txt{order:2;border-right:0;border-left:1px solid var(--line)}
.two{display:grid;grid-template-columns:1fr 1fr;border-bottom:1px solid var(--line)}
.two>div{padding:40px 32px}
.two>div+div{border-left:1px solid var(--line)}
.two h3{font-size:24px;letter-spacing:-.02em;margin:10px 0 16px}
table.v{width:100%;border-collapse:collapse;font-size:14px}
table.v th{text-align:left;font:600 11.5px/1 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);padding:0 10px 10px 0;border-bottom:1px solid var(--ink)}
table.v td{padding:11px 10px 11px 0;border-bottom:1px solid var(--line)}
table.v td:nth-child(n+3){font-family:var(--mono);font-size:13px;white-space:nowrap}
table.v td:last-child{color:var(--tx-accent);font-weight:700}
/* On wide screens the validation half gets more room, so each case and
   reference fits on one line. */
@media (min-width:901px){.two.val{grid-template-columns:1.4fr 1fr}table.v td{white-space:nowrap}}
/* The measured-boards table: only its last column (the error) is a figure. */
table.v.m td:nth-child(3){font-family:inherit;font-size:14px;color:var(--muted)}
.vlabel2{display:block;margin:40px 0 16px}
.vnote{margin:12px 0 0;font-size:13px;color:var(--muted)}
.limits{list-style:none;margin:0;padding:0}
.limits li{padding:11px 0 11px 28px;border-bottom:1px solid var(--line);position:relative;color:var(--muted)}
.limits li::before{content:"\2014";position:absolute;left:0;font-family:var(--mono);color:var(--ink)}
.vfig{position:relative;margin-top:24px;border:1px solid var(--line);background:#fff;line-height:0}
.vfig img{width:100%}
.steps{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:1px solid var(--line)}
.step{padding:34px 32px;border-right:1px solid var(--line)}
.step:last-child{border-right:0}
.step b{font:600 13px/1 var(--mono);color:var(--tx-accent)}
.step h3{font-size:21px;margin:14px 0 8px;letter-spacing:-.01em}
.step p{margin:0;color:var(--muted);font-size:15px}
.cli{padding:32px;border-bottom:1px solid var(--line);display:grid;grid-template-columns:1fr 1.6fr;gap:32px;align-items:center}
.cli p{color:var(--muted);margin:8px 0 0}
.cli h3{font-size:24px;margin:10px 0 0;letter-spacing:-.02em}
.suite{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:1px solid var(--line)}
.suite-card{display:flex;align-items:center;gap:14px;padding:24px 32px;border-right:1px solid var(--line);text-decoration:none}
.suite-card:last-child{border-right:0}
.suite-card:hover{background:var(--card)}
.suite-card .m{width:40px;height:40px;object-fit:contain}
.suite-card span:not(.pill){flex:1;color:var(--muted);font-size:14px}
.suite-card b{color:var(--ink);font-size:16px;margin-right:4px}
.suite-card[aria-current]{background:var(--card);box-shadow:inset 0 -3px 0 var(--accent)}
.cta{background:var(--accent);color:#fff;padding:64px 32px;display:flex;justify-content:space-between;align-items:center;gap:30px;flex-wrap:wrap}
.cta h2{font-size:clamp(30px,3.6vw,46px);letter-spacing:-.03em;line-height:1.05;margin:0;max-width:16ch}
.cta p{margin:10px 0 0;opacity:.85}
.cta .btn{background:#fff;color:var(--ink);border-color:#fff}
.cta .btn.ghost{background:transparent;color:#fff;border-color:rgba(255,255,255,.6)}
footer{display:flex;justify-content:space-between;gap:16px;padding:22px 32px;font:500 12px/1.5 var(--mono);color:var(--muted);flex-wrap:wrap}
@media (max-width:900px){.hero,.feat,.compare,.two,.cli{grid-template-columns:1fr}.hero .l,.feat .txt,.compare .txt{border-right:0}.feat.flip .txt,.compare.flip .txt{order:0;border-left:0}.stats{grid-template-columns:1fr 1fr}.steps,.suite{grid-template-columns:1fr}.nav a.l{display:none}}
"""


B2_CSS = r"""
html[data-color="dark"]{--paper:#2a2b2f;--card:#323438;--ink:#ecebe6;--muted:#adaaa3;--line:#45474d;--tx-accent:var(--accent-hi);--hl:color-mix(in srgb,var(--accent-hi) 30%,transparent)}
html[data-color="dark"] .pill{background:#3c3e43;color:#c6c3bb}
html[data-color="dark"] .pill.released{background:#33473a;color:#a6dcb2}
html[data-color="dark"] .pill.pre{background:#4a3d30;color:#f3c18a}
html[data-color="dark"] .pill.early{background:#333e57;color:#bccafc}
a.pill.version{text-decoration:none;font-variant-numeric:tabular-nums}
a.pill.version:hover{color:var(--ink)}
.pill.version[hidden]{display:none}
.spec dd.status{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
html[data-color="dark"] .fig .img,html[data-color="dark"] .feat .vis,html[data-color="dark"] .compare .vis{background:#1f2023}
html[data-color="dark"] .vfig{background:#1f2023;border-color:var(--line)}
html[data-color="dark"] .vfig img{filter:invert(.88) hue-rotate(180deg) saturate(1.3)}
html[data-color="dark"] .btn.ghost{border-color:#6a6c72}
html[data-color="dark"] .code{background:#1c1d20;border-color:var(--line)}
html[data-color="dark"] table.v th{border-bottom-color:#73757b}
html[data-color="dark"] .nav{background:rgba(42,43,47,.94);backdrop-filter:blur(10px)}
html[data-color="dark"] .cta .btn{color:#121418}
html[data-color="dark"] .cta .btn.ghost{color:#fff}
html:not([data-color="dark"]) .on-dark,html[data-color="dark"] .on-light{display:none!important}
.theme-toggle{width:38px;height:38px;flex:none;border-radius:4px;border:1px solid var(--line);background:transparent;color:var(--muted);display:inline-flex;align-items:center;justify-content:center;cursor:pointer;padding:0}
.theme-toggle:hover{color:var(--ink);border-color:var(--ink)}
.theme-toggle:focus-visible{outline:2px solid var(--tx-accent);outline-offset:2px}
.theme-toggle svg{width:18px;height:18px}
"""


THEME_HEAD = """
<meta name="color-scheme" content="light dark">
<script>
  (function () {
    var saved = null;
    try { saved = localStorage.getItem('theme'); } catch (e) {}
    var dark = saved ? saved === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches;
    document.documentElement.setAttribute('data-color', dark ? 'dark' : 'light');
  })();
</script>"""

THEME_JS = """<script>
  (function () {
    var root = document.documentElement, btn = document.querySelector('.theme-toggle');
    var label = function () {
      btn.setAttribute('aria-label', root.getAttribute('data-color') === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
    };
    label();
    btn.addEventListener('click', function () {
      var next = root.getAttribute('data-color') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-color', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
      label();
    });
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function (e) {
      var saved = null;
      try { saved = localStorage.getItem('theme'); } catch (err) {}
      if (!saved) { root.setAttribute('data-color', e.matches ? 'dark' : 'light'); label(); }
    });
  })();
</script>"""

LOCAL_LINKS_JS = """<script>
  /* Opened from disk (file://), a link to a folder shows a file listing rather
     than the page: point such links at the folder's index.html. Online,
     where the server does that itself, this does nothing. */
  if (location.protocol === 'file:') {
    document.querySelectorAll('a[href]').forEach(function (a) {
      var h = a.getAttribute('href');
      if (!/^([a-z]+:|#|\\/\\/)/i.test(h) && /\\/$/.test(h)) a.setAttribute('href', h + 'index.html');
    });
  }
</script>"""

TOGGLE = ('<button class="theme-toggle" type="button" aria-label="Switch to dark theme">'
          '<svg class="on-light" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
          '<svg class="on-dark" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 1.5v2.5M12 20v2.5M1.5 12H4M20 12h2.5M4.6 4.6l1.8 1.8M17.6 17.6l1.8 1.8M4.6 19.4l1.8-1.8M17.6 6.4l1.8-1.8"/></svg>'
          '</button>')


# Leave the documentation link within reach when the other section links collapse.
DOCS_NAV_CSS = """
.nav .docs {white-space:nowrap}
.docs-start {padding:22px 32px;border-bottom:1px solid var(--line)}
@media(max-width:1120px){
  .nav .role {display:none}
  .nav {gap:18px}
}
@media(max-width:900px){
  .nav a.docs {display:inline-flex}
  .nav {padding:16px 20px}
  .two>div,.cli>div,.feat>div {min-width:0;overflow-x:auto}
}
@media(max-width:570px){
  .nav .btn {display:none}
  .nav {gap:12px;padding:12px 14px}
  .nav .word {height:19px}
  .nav .home {margin:0;padding-right:10px}
  .nav a.docs {font-size:11px}
  .docs-start {padding:18px}
}
@media(max-width:365px){.nav .home {display:none}}
"""


def build_b(key):
    t = TOOLS[key]
    v = "b"
    # A tool with the "early" status has a private repository, so its page links to
    # no GitHub repo: its request-access buttons stand alone.
    public = t["status"][1] != "early"
    docs = t.get("docs") if SITE else None
    docs_nav = f'<a class="l docs" href="{docs}">Documentation</a>' if docs else ""
    docs_label = t.get("docs_label", "Tutorials and user guide")
    docs_start = (f'<div class="docs-start">'
                  f'<a class="btn primary" href="{docs}">{docs_label} {ARROW}</a></div>\n'
                  if docs else "")
    gh_nav = f'<a class="btn ghost sm" href="{t["cta2"][1]}">{GH_SVG}GitHub</a>' if public else ""
    gh_hero = f'<a class="btn ghost" href="{t["cta2"][1]}">{GH_SVG}{t["cta2"][0]}</a>' if public else ""
    gh_cta = f'<a class="btn ghost" href="{t["cta2"][1]}">{GH_SVG}GitHub</a>' if public else ""
    hero_img, hero_alt, hero_kind, hero_title = t["hero"]
    stats = "".join(f'<div class="stat"><b>{v}</b><span>{l}</span></div>' for v, l in t["stats"])
    feats = []
    for i, p in enumerate(t["pillars"]):
        lis = "".join(f"<li>{x}</li>" for x in p["li"])
        flip = " flip" if i % 2 else ""
        feats.append(f'''<div class="sec-h"><span>{i + 1:02d}</span>{p["k"]}<i></i></div>
<div class="feat{flip}">
  <div class="txt"><span class="label">{t["name"]} / {p["k"]}</span><h3>{p["t"]}</h3><p>{p["b"]}</p><ul>{lis}</ul></div>
  <div class="vis">{tag(p["kind"])}{visual(p, t)}</div>
</div>''')
    vt = t["vtable"]
    thead = "".join(f"<th>{c}</th>" for c in vt["cols"])
    tbody = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in vt["rows"])
    vimg = (f'<div class="vfig">{tag("real")}<img src="{t["vimg"][0]}" alt="{t["vimg"][1]}"></div>'
            if t["vimg"] else "")
    # An optional second table (FYTA: against measured boards), under the first.
    validation_title = t.get("validation_title", "The numbers, and where they come from.")
    limits_label = t.get("limits_label", "Stated plainly")
    limits_title = t.get("limits_title", f"What {t['name']} doesn't do (yet).")
    verify = ""
    if t.get("verify"):
        verify = (f'<div class="ctas" style="margin-top:26px"><a class="btn primary" href="{t["verify"]}">'
                  f'Verification results and procedures {ARROW}</a></div>')
        if key in ("fypa", "fysa"):
            # Five columns: let the figures wrap on a phone so that the error stays in view.
            verify = ('<style>@media(max-width:570px){table.v td:nth-child(3),table.v td:nth-child(4)'
                      '{white-space:normal;font-size:12px}table.v td:nth-child(5){font-size:12px;'
                      'padding-right:0}}</style>') + verify
        if key == "fysa":
            verify = ('<style>@media(max-width:570px){table.v th,table.v td,table.v td:first-child'
                      '{font-size:11px;padding-right:6px;white-space:normal}}</style>') + verify
    vt2 = t.get("vtable2")
    vtable2 = ""
    if vt2:
        th2 = "".join(f"<th>{c}</th>" for c in vt2["cols"])
        tb2 = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in vt2["rows"])
        note2 = f'<p class="vnote">{vt2["note"]}</p>' if vt2.get("note") else ""
        vtable2 = (f'<span class="label vlabel2">{vt2["label"]}</span>'
                   f'<table class="v m"><thead><tr>{th2}</tr></thead><tbody>{tb2}</tbody></table>{note2}')
    limits = "".join(f"<li>{x}</li>" for x in t["limits"])
    steps = "".join(f'<div class="step"><b>STEP {i + 1:02d}</b><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(t["steps"]))
    n = len(t["pillars"])
    c = t["compare"]
    transient = SITE and key == "fysa"
    head = THEME_HEAD + (transient_player.styles("../assets/docs/fysa/") if transient else "")
    hero = transient_player.feature("../") if transient else f'''<figure class="fig"><div class="img">{tag(hero_kind)}<img src="{hero_img}" alt="{hero_alt}"></div>
<figcaption><span><b>FIG. 1</b> &mdash; {hero_title}</span><span>{"Real capture" if hero_kind == "real" else "Illustrative example"}</span></figcaption></figure>'''
    body = f'''
<div class="frame">
<div class="ramp"></div>
<header class="nav">
  <a class="home" href="{"../" if SITE else "index.html"}" aria-label="Copperhead PCB Analysis Suite home"><img src="../assets/copperhead-gem.svg" alt=""></a>
  <a href="{tool_href(v, key)}"><img class="word {key} on-light" src="{t["word"]}" alt="{t["name"]}"><img class="word {key} on-dark" src="{t["word_dark"]}" alt="{t["name"]}"></a>
  <span class="role">{t["role"]}</span>
  <span class="sp"></span>
  <a class="l" href="#capabilities">Capabilities</a><a class="l" href="#validation">Validation</a><a class="l" href="#start">Get started</a>{docs_nav}
  {gh_nav}
  {TOGGLE}
</header>

<section class="hero">
  <div class="l">
    <span class="label"><b>&#9632;</b> <a class="suite-link" href="{"../" if SITE else "index.html"}">Copperhead PCB Analysis Suite</a> &middot; {t["expansion"]}</span>
    <h1>{headline(t, "hl")}</h1>
    <p class="lede">{t["lede"]}</p>
    <div class="ctas"><a class="btn primary" href="{t["cta"][1]}">{t["cta"][0]} {ARROW}</a>{gh_hero}</div>
  </div>
  <aside class="spec">
    <img class="mark-big {key}" src="{t["mark"]}" alt="">
    <h2>At a glance</h2>
    <dl>
      <dt>Status</dt><dd class="status">{status_pill(t)}{version_pill(t)}</dd>
      <dt>Reads</dt><dd>{", ".join(t["formats"])}</dd>
      <dt>Analyses</dt><dd>{", ".join(p["k"] for p in t["pillars"][:4])}</dd>
      <dt>Outputs</dt><dd>Heatmaps, tables, HTML / PDF reports, JSON</dd>
      <dt>Runs on</dt><dd>Windows; Linux and macOS from source</dd>
      <dt>{t.get("licence", ("Licence", "AGPL-3.0, free"))[0]}</dt><dd>{t.get("licence", ("Licence", "AGPL-3.0, free"))[1]}</dd>
    </dl>
  </aside>
</section>

{hero}

<section class="stats" id="validation-stats">{stats}</section>
<p class="statnote">{t["stats_note"]}</p>

<div id="capabilities" class="sec-h" style="background:var(--card)">Capabilities &middot; {n} sections<i></i></div>
{"".join(feats)}

<div class="sec-h"><span>{n + 1:02d}</span>Before &amp; after<i></i></div>
<section class="compare{" flip" if n % 2 else ""}">
  <div class="txt"><span class="label">Drag to compare</span><h3>{c["t"]}</h3><p>{c["b"]}</p></div>
  <div class="vis">{tag(t["compare"].get("kind", "ill"))}{compare_html(t)}</div>
</section>

<div class="sec-h" id="validation"><span>{n + 2:02d}</span>Validation &amp; limits<i></i></div>
<section class="two val">
  <div><span class="label">{vt.get("label", "Against closed-form answers")}</span><h3>{validation_title}</h3>
    <table class="v"><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table>{vtable2}{verify}{vimg}</div>
  <div><span class="label">{limits_label}</span><h3>{limits_title}</h3><ul class="limits">{limits}</ul></div>
</section>

<div class="sec-h" id="start"><span>{n + 3:02d}</span>Get started<i></i></div>
<section class="steps">{steps}</section>
{docs_start}<section class="cli"><div><span class="label">Command line</span><h3>Scriptable, end to end.</h3><p>JSON output and exit codes, for scripts and CI.</p></div>{code_html(t)}</section>

<div class="sec-h"><span>{n + 4:02d}</span>The suite<i></i></div>
<section class="suite">{suite_cards(v, key)}</section>

<section class="cta"><div><h2>{t.get("cta_h", "Free, open source, and yours to check.")}</h2><p>{t.get("cta_p", "AGPL-3.0. No licence server, no seat count.")}</p></div>
<div class="ctas" style="margin:0"><a class="btn" href="{t["cta"][1]}">{t["cta"][0]} {ARROW}</a>{gh_cta}</div></section>
<footer><span>&copy; 2026 Anarthrous EDA &middot; <a href="{"../" if SITE else "index.html"}">Copperhead PCB Analysis Suite</a></span><span>{t["name"]} &middot; {t["expansion"]}</span><a href="https://github.com/anarthrous-eda">github.com/anarthrous-eda</a></footer>
</div>
'''
    return page(v, key, t["name"], B_CSS + B2_CSS + (DOCS_NAV_CSS if docs else ""), body + THEME_JS + RELEASE_JS + LOCAL_LINKS_JS, "light dark", head=head)


# ======================================================================== C
C_CSS = r"""
:root{--bg:#ffffff;--ink:#0d0f13;--muted:#5a606a;--soft:#f3f4f6;--line:#e6e7eb;--w-ink:#e6e6e6;--w-muted:#9aa3af}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,"Segoe UI",system-ui,sans-serif;-webkit-font-smoothing:antialiased;padding-bottom:80px;overflow-x:hidden}
a{color:inherit}
.nav{position:absolute;top:0;left:0;right:0;z-index:20}
.nav .in{max-width:1280px;margin:auto;display:flex;align-items:center;gap:22px;padding:22px 32px}
.brand{display:flex;gap:10px;align-items:center;font-weight:750;text-decoration:none;font-size:15px}
.brand img{height:22px}
.tools{display:flex;gap:6px;padding:5px;border-radius:999px;background:rgba(255,255,255,.65);backdrop-filter:blur(10px);border:1px solid rgba(0,0,0,.06)}
.tools a{text-decoration:none;font-weight:650;font-size:14px;padding:7px 14px;border-radius:999px;color:var(--muted)}
.tools a[aria-current]{background:var(--ink);color:#fff}
.sp{flex:1}
.btn{display:inline-flex;align-items:center;gap:9px;padding:15px 26px;border-radius:999px;font-weight:700;text-decoration:none;font-size:15.5px;transition:transform .15s}
.btn:hover{transform:translateY(-2px)}
.btn svg{width:17px;height:17px}
.btn.primary{background:var(--ink);color:#fff}
.btn.ghost{background:rgba(255,255,255,.7);border:1px solid rgba(0,0,0,.12);backdrop-filter:blur(8px)}
.btn.sm{padding:10px 16px;font-size:14px}
.hero{position:relative;padding:150px 32px 0;overflow:hidden}
.mesh{position:absolute;inset:-25% -15% 20% -15%;background:radial-gradient(32% 42% at 18% 30%,var(--r1),transparent 62%),radial-gradient(30% 40% at 82% 18%,var(--r3),transparent 62%),radial-gradient(36% 40% at 60% 62%,var(--r2),transparent 62%),radial-gradient(24% 30% at 92% 70%,var(--r4),transparent 62%);filter:blur(70px);opacity:.5;animation:drift 18s ease-in-out infinite alternate}
@keyframes drift{to{transform:translate(2%,3%) scale(1.06)}}
.hero .in{position:relative;max-width:1280px;margin:auto;display:grid;grid-template-columns:1.5fr 1fr;gap:40px;align-items:center}
.eyebrow{display:inline-flex;gap:10px;align-items:center;font-weight:650;font-size:14px;padding:6px 14px 6px 6px;border-radius:999px;background:rgba(255,255,255,.75);border:1px solid rgba(0,0,0,.06)}
.eyebrow img{width:28px;height:28px}
.pill{font-size:12px;font-weight:700;padding:3px 10px;border-radius:999px;background:var(--soft);color:var(--muted)}
.pill.released{background:#dff3e6;color:#22663e}
.pill.pre{background:#fdebd6;color:#8a5420}
.pill.early{background:#e2e8f6;color:#34507a}
h1{font-size:clamp(48px,7.6vw,104px);line-height:.96;letter-spacing:-.05em;margin:26px 0 26px;font-weight:820}
h1 .u{position:relative;white-space:nowrap}
h1 .u::after{content:"";position:absolute;left:0;right:0;bottom:.02em;height:.13em;border-radius:99px;background:var(--ramp)}
.lede{font-size:20px;color:#2f343c;max-width:620px;margin:0}
.ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px}
.markwrap{position:relative;display:flex;justify-content:center}
.markwrap img{width:min(400px,90%);filter:drop-shadow(0 30px 50px rgba(0,0,0,.25));animation:float 6s ease-in-out infinite}
@keyframes float{50%{transform:translateY(-14px) rotate(-2deg)}}
.shot{position:relative;max-width:1280px;margin:70px auto 0;border-radius:28px;overflow:hidden;box-shadow:0 40px 100px -30px rgba(0,0,0,.45);border:1px solid rgba(0,0,0,.08);background:#1e1e1e;line-height:0}
.shot img{width:100%}
.marquee{margin-top:70px;border-block:1px solid var(--line);overflow:hidden;padding:18px 0;white-space:nowrap}
.marquee .track{display:inline-flex;gap:14px;animation:scroll 40s linear infinite}
.marquee span{font-weight:700;font-size:15px;padding:9px 18px;border-radius:999px;background:var(--soft)}
.marquee span:nth-child(3n+1){background:color-mix(in srgb,var(--r2) 14%,white)}
@keyframes scroll{to{transform:translateX(-50%)}}
.sec{max-width:1280px;margin:0 auto;padding:120px 32px 0}
.kicker{display:inline-block;font-weight:750;font-size:13px;letter-spacing:.1em;text-transform:uppercase;padding:6px 12px;border-radius:999px;background:var(--ink);color:#fff}
h2{font-size:clamp(36px,5vw,66px);letter-spacing:-.045em;line-height:1;margin:18px 0 18px;font-weight:800;max-width:17ch}
.intro{font-size:19px;color:var(--muted);max-width:640px;margin:0}
.bento{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;margin-top:48px}
.tile{position:relative;border-radius:28px;overflow:hidden;background:#111318;min-height:340px;color:#fff;display:flex;flex-direction:column}
.tile.s4{grid-column:span 4}.tile.s3{grid-column:span 3}.tile.s2{grid-column:span 2}
.tile .vis{flex:1;display:flex;align-items:center;justify-content:center;overflow:hidden;min-height:0}
.tile .vis>img{width:100%;height:100%;object-fit:cover;transition:transform .5s ease}
.tile:hover .vis>img{transform:scale(1.04)}
.tile .vis .widget{padding:22px}
.tile .txt{padding:20px 24px 24px;background:linear-gradient(transparent,rgba(0,0,0,.55))}
.tile .txt small{display:block;font-weight:700;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--bright)}
.tile .txt b{display:block;font-size:21px;letter-spacing:-.02em;line-height:1.2;margin-top:4px}
.tile .txt p{margin:6px 0 0;font-size:14.5px;color:#c4c9d1}
.tile .tag{top:16px;right:16px}
.dark{background:var(--ink);color:#fff;border-radius:36px;margin:120px 16px 0;padding:90px 0}
.dark .sec{padding-top:0}
.dark .intro{color:#aab1bb}
.dark .kicker{background:#fff;color:var(--ink)}
.cmp{display:grid;grid-template-columns:1fr 1.5fr;gap:56px;align-items:center}
.cmp .vis{position:relative;border-radius:24px;overflow:hidden;border:1px solid rgba(255,255,255,.12)}
.nums{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:70px}
.num{padding:26px;border-radius:22px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08)}
.num b{display:inline-block;font-size:44px;font-weight:800;letter-spacing:-.04em;line-height:1.05;background:var(--ramp-text);-webkit-background-clip:text;background-clip:text;color:transparent}
.num span{display:block;color:#aab1bb;font-size:14px}
.numnote{color:#7d8590;font-size:13.5px;margin-top:16px}
.why{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:48px}
.card{padding:32px;border-radius:28px;background:var(--soft)}
.card .ic{width:52px;height:52px;border-radius:16px;background:var(--ramp);margin-bottom:22px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:22px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
.card h3{font-size:23px;letter-spacing:-.02em;margin:0 0 8px;line-height:1.15}
.card p{margin:0;color:var(--muted)}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:40px}
.step{padding:30px;border-radius:28px;border:2px solid var(--line)}
.step::before{counter-increment:s;content:counter(s);display:flex;align-items:center;justify-content:center;width:42px;height:42px;border-radius:50%;background:var(--ink);color:#fff;font-weight:800;margin-bottom:18px}
.step h3{font-size:21px;margin:0 0 6px;letter-spacing:-.02em}
.step p{margin:0;color:var(--muted)}
.cli{margin-top:16px}
.faq{display:grid;grid-template-columns:1fr 1.4fr;gap:56px;align-items:start}
details{border-bottom:1px solid var(--line);padding:22px 0}
summary{cursor:pointer;font-weight:750;font-size:19px;list-style:none;display:flex;justify-content:space-between;gap:16px}
summary::after{content:"+";font-size:26px;line-height:1;transition:transform .2s}
details[open] summary::after{transform:rotate(45deg)}
details p{margin:12px 0 0;color:var(--muted)}
.limits{margin-top:26px;padding:24px 28px;border-radius:22px;background:var(--soft)}
.limits b{display:block;margin-bottom:6px}
.limits ul{margin:0;padding-left:18px;color:var(--muted);font-size:15px}
.suite{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:40px}
.suite-card{position:relative;overflow:hidden;display:flex;align-items:center;gap:16px;padding:26px;border-radius:26px;text-decoration:none;background:var(--soft);transition:transform .2s}
.suite-card:hover{transform:translateY(-3px)}
.suite-card::before{content:"";position:absolute;inset:auto 0 0 0;height:5px;background:var(--ramp)}
.suite-card .m{width:54px;height:54px;object-fit:contain}
.suite-card span:not(.pill){flex:1;color:var(--muted)}
.suite-card b{display:block;color:var(--ink);font-size:19px}
.suite-card[aria-current]{background:#fff;box-shadow:0 0 0 2px var(--ink)}
.cta{position:relative;overflow:hidden;max-width:1280px;margin:120px auto 0;border-radius:40px;padding:100px 40px;text-align:center}
.cta .mesh{inset:-30%;opacity:.6}
.cta>*:not(.mesh){position:relative}
.cta h2{margin:0 auto 16px}
.cta p{font-size:19px;color:#2f343c;margin:0 auto 32px;max-width:540px}
.cta .ctas{justify-content:center}
footer{max-width:1280px;margin:60px auto 0;padding:0 32px;color:var(--muted);font-size:14px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
@media (max-width:900px){.hero .in,.cmp,.faq{grid-template-columns:1fr}.markwrap{display:none}.bento{grid-template-columns:1fr}.tile.s4,.tile.s3,.tile.s2{grid-column:auto}.nums{grid-template-columns:1fr 1fr}.why,.steps,.suite{grid-template-columns:1fr}.tools{display:none}}
"""

BENTO = {  # (pillar index, span) ; first tile is the big one
    "fypa": [(0, 4), (2, 2), (3, 2), (1, 2), (4, 2)],
    "fysa": [(2, 4), (3, 2), (1, 2), (0, 2), (4, 2)],
    "fyta": [(0, 4), (1, 2), (2, 2), (3, 2), (4, 2)],
}


def build_c(key):
    t = TOOLS[key]
    hero_img, hero_alt, hero_kind, hero_title = t["hero"]
    tiles = []
    for idx, span in BENTO[key]:
        p = t["pillars"][idx]
        tiles.append(f'''<article class="tile s{span}">{tag(p["kind"])}<div class="vis">{visual(p, t)}</div>
<div class="txt"><small>{p["k"]}</small><b>{p["t"]}</b><p>{p["cap"]}</p></div></article>''')
    words = t["formats"] + [p["k"] for p in t["pillars"]] + ["Open source", "AGPL-3.0", "Free"]
    chips = "".join(f"<span>{w}</span>" for w in words) * 2
    nums = "".join(f'<div class="num"><b>{v}</b><span>{l}</span></div>' for v, l in t["stats"])
    steps = "".join(f'<div class="step"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["steps"])
    faq = "".join(f"<details{' open' if i == 0 else ''}><summary>{q}</summary><p>{a}</p></details>"
                  for i, (q, a) in enumerate(t["faq"]))
    limits = "".join(f"<li>{x}</li>" for x in t["limits"])
    tools_nav = "".join(f'<a href="c-{k}.html"{" aria-current=page" if k == key else ""}>{TOOLS[k]["name"]}</a>' for k in ORDER)
    c = t["compare"]
    head = f'{t["head_a"]} <span class="u">{t["head_em"]}</span>{" " + t["head_b"] if t["head_b"] else ""}'
    body = f'''
<header class="nav"><div class="in">
  <a class="brand" href="c-{key}.html"><img src="../assets/copperhead-gem.svg" alt="">Copperhead</a>
  <span class="sp"></span>
  <nav class="tools" aria-label="Tools">{tools_nav}</nav>
  <span class="sp"></span>
  <a class="btn ghost sm" href="{t["cta2"][1]}">{GH_SVG}GitHub</a>
</div></header>

<section class="hero"><div class="mesh"></div>
  <div class="in">
    <div>
      <span class="eyebrow"><img src="{t["icon"]}" alt="">{t["name"]} &middot; {t["role"]} {status_pill(t)}</span>
      <h1>{head}</h1>
      <p class="lede">{t["lede"]}</p>
      <div class="ctas"><a class="btn primary" href="{t["cta"][1]}">{t["cta"][0]} {ARROW}</a><a class="btn ghost" href="{t["cta2"][1]}">{GH_SVG}{t["cta2"][0]}</a></div>
    </div>
    <div class="markwrap"><img src="{t["mark"]}" alt=""></div>
  </div>
  <div class="shot">{tag(hero_kind)}<img src="{hero_img}" alt="{hero_alt}"></div>
</section>

<div class="marquee" aria-hidden="true"><div class="track">{chips}</div></div>

<section class="sec">
  <span class="kicker">Capabilities</span>
  <h2>Analysis you'd usually pay thousands for.</h2>
  <p class="intro">{t["expansion"]}: what it shows you, at a glance.</p>
  <div class="bento">{"".join(tiles)}</div>
</section>

<div class="dark">
  <section class="sec"><div class="cmp">
    <div><span class="kicker">Drag to compare</span><h2>{c["t"]}</h2><p class="intro">{c["b"]}</p></div>
    <div class="vis">{tag(t["compare"].get("kind", "ill"))}{compare_html(t)}</div>
  </div>
  <div class="nums">{nums}</div><p class="numnote">{t["stats_note"]}</p></section>
</div>

<section class="sec">
  <span class="kicker">Why {t["name"]}</span>
  <h2>Serious analysis, without the seat licence.</h2>
  <div class="why">
    <div class="card"><div class="ic">&pound;0</div><h3>Free and open source</h3><p>AGPL-3.0. No licence server, no seat count, no sales call. Read the solver if you want to.</p></div>
    <div class="card"><div class="ic">&#8681;</div><h3>Reads your design directly</h3><p>{", ".join(t["formats"][:3])}. No export step, and your design files are never changed.</p></div>
    <div class="card"><div class="ic">&#10003;</div><h3>Validated in the open</h3><p>Every solver checked against closed-form answers, with the cases in the repository to rerun.</p></div>
  </div>
</section>

<section class="sec">
  <span class="kicker">Get started</span>
  <h2>Three steps to your first answer.</h2>
  <div class="steps">{steps}</div>
  <div class="cli">{code_html(t)}</div>
</section>

<section class="sec"><div class="faq">
  <div><span class="kicker">Questions</span><h2>Good to know.</h2>
  <div class="limits"><b>What it doesn't do (yet)</b><ul>{limits}</ul></div></div>
  <div>{faq}</div>
</div></section>

<section class="sec">
  <span class="kicker">The suite</span>
  <h2>Power, signal and thermal.</h2>
  <div class="suite">{suite_cards("c", key)}</div>
</section>

<section class="cta"><div class="mesh"></div>
  <h2>Put {t["name"]} on your next board.</h2>
  <p>Free and open source, from the people building the Copperhead suite.</p>
  <div class="ctas"><a class="btn primary" href="{t["cta"][1]}">{t["cta"][0]} {ARROW}</a><a class="btn ghost" href="{t["cta2"][1]}">{GH_SVG}{t["cta2"][0]}</a></div>
</section>

<footer><span>&copy; 2026 Anarthrous EDA &middot; Copperhead PCB Analysis Suite</span><a href="https://github.com/anarthrous-eda">github.com/anarthrous-eda</a></footer>
'''
    return page("c", key, t["name"], C_CSS, body, "light")


# ======================================================================== gallery
def build_index():
    cards = []
    for d, (name, desc, ref) in DIRS.items():
        links = "".join(f'<a href="{d}-{k}.html" style="{style_vars(TOOLS[k])}"><img src="shots/{d}-{k}.png" alt="" loading="lazy"><span><img class="ic" src="{TOOLS[k]["icon"]}" alt="">{TOOLS[k]["name"]}</span></a>'
                        for k in ORDER)
        cards.append(f'''<section class="dir"><header><span class="letter">{d.upper()}</span><div><h2>{name}</h2><p>{desc}</p><p class="ref">In the spirit of {ref}</p></div></header>
<div class="grid">{links}</div></section>''')
    return f'''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Copperhead tool pages &middot; mockups</title>
<link rel="icon" href="../assets/copperhead-gem.svg" type="image/svg+xml">
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#eef0f3;color:#16202c;font:16px/1.55 Inter,"Segoe UI",system-ui,sans-serif}}
main{{max-width:1200px;margin:auto;padding:48px 24px 80px}}
h1{{font-size:40px;letter-spacing:-.03em;margin:0 0 8px}}
.lead{{color:#4a5563;max-width:760px;margin:0 0 10px}}
.note{{display:flex;gap:18px;flex-wrap:wrap;font-size:14px;color:#4a5563;margin:18px 0 36px}}
.note span{{display:inline-flex;gap:8px;align-items:center}}
.note i{{display:inline-block;padding:4px 8px;border-radius:999px;font:600 11px/1 system-ui;letter-spacing:.06em;text-transform:uppercase;font-style:normal}}
.dir{{background:#fff;border-radius:16px;padding:26px;margin-bottom:22px}}
.dir header{{display:flex;gap:18px;align-items:flex-start;margin-bottom:18px}}
.letter{{flex:none;width:48px;height:48px;border-radius:12px;background:#16202c;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px}}
.dir h2{{margin:0;font-size:24px}} .dir p{{margin:2px 0 0;color:#4a5563}} .ref{{font-size:13.5px;color:#6b7685!important}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}}
.grid a{{display:block;text-decoration:none;color:inherit;border-radius:12px;overflow:hidden;border:1px solid #e3e7ec;transition:transform .15s,box-shadow .15s}}
.grid a:hover{{transform:translateY(-3px);box-shadow:0 14px 30px -12px rgba(0,0,0,.3)}}
.grid a>img{{display:block;width:100%;aspect-ratio:16/11;object-fit:cover;object-position:top;background:#ddd}}
.grid span{{display:flex;gap:8px;align-items:center;padding:10px 12px;font-weight:650;border-top:3px solid var(--accent)}}
.grid .ic{{width:22px;height:22px}}
@media (max-width:760px){{.grid{{grid-template-columns:1fr}}}}
</style></head><body><main>
<h1>Tool page mockups</h1>
<p class="lead">Three design directions, each built out for FYPA, FYSA and FYTA with the same real copy (from the READMEs, docs and validation pages), so they can be compared like for like. Every page has a switcher at the bottom to jump between directions and tools.</p>
<div class="note"><span><i style="background:#167846;color:#fff">Real capture</i> a screenshot from the tool</span><span><i style="background:#1d2027;color:#e6e6e6">Illustrative</i> computed for the mockup (a real solve, not tool output): replace with captures</span></div>
{"".join(cards)}
</main></body></html>
'''


# ======================================================================== the suite homepage
HOME = {  # the homepage's own copy for each tool (unchanged from the hand-written page)
    "fypa": "Finite-element analysis of PCB power delivery networks. FYPA computes the DC drop across planes, "
            "pours and vias, so you can see where voltage is lost before the board is built.",
    "fysa": "Signal-integrity analysis of PCB transmission lines. FYSA pairs a finite-element field solver with "
            "Y-parameter network analysis to show how traces behave between driver and receiver.",
    "fyta": "Steady-state thermal analysis of PCBs. FYTA models how heat spreads from components through the "
            "copper and finds the hotspots, using part models built on &theta;<sub>JC</sub> and &theta;<sub>JB</sub>.",
}
HOME_FIGS = [  # (tool, image, kind, caption, whole): whole=True shows the full image (no crop)
    ("fypa", "assets/tools/fypa-hero.webp", "real", "FYPA &middot; voltage drop across the 2V5_SL plane in 3D, 16-layer board", False),
    ("fysa", "assets/tools/fysa-field.webp", "real", "FYSA &middot; odd-mode field around a microstrip pair", True),
    ("fyta", "assets/tools/fyta-hero.webp", "real", "FYTA &middot; Oven_LED_pcb in 3D, top layer temperature", True),
]
MAIL_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="4.5" width="19" height="15" rx="2"/>'
            '<path d="M3 6l9 7 9-7"/></svg>')

HOME_CSS = r"""
.nav .brand{display:flex;align-items:center;gap:10px;text-decoration:none;font:600 12px/1 var(--mono);letter-spacing:.14em;color:var(--muted)}
.nav .brand img{height:22px;width:auto;display:block}
.nav a.l.tool-link{font-size:18px}
.nav a.l.tool-link:hover{text-decoration:underline;text-underline-offset:5px}
/* Tool names and role lines in each tool's icon colour, in both themes. */
.tools .tool .role{color:var(--accent)}
.top{padding:64px 32px 52px;display:flex;flex-direction:column;align-items:center;gap:22px;border-bottom:1px solid var(--line);text-align:center}
.top .eyebrow{font-size:12px;letter-spacing:3px;color:var(--muted);font-weight:600;margin:0}
.lockup{display:flex;align-items:center;justify-content:center;gap:22px;margin:0}
.lockup .gem{width:clamp(64px,14vw,104px);height:auto;flex:none}
.lockup .wordmark{width:clamp(220px,52vw,420px);height:auto}
.top .divider{width:min(560px,90%);height:2px;background:#B87333;opacity:.6;border:0;margin:0}
.top .lede{max-width:640px;font-size:18.5px;margin:4px 0 0;color:var(--muted)}
.imports{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px 10px}
.imports .label{margin-right:4px}
.chip{font-size:14px;font-weight:600;padding:5px 12px;border:1px solid var(--line);border-radius:3px;background:var(--card)}
.glance{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid var(--line)}
.glance div{padding:22px 32px;border-right:1px solid var(--line)}
.glance div:last-child{border-right:0}
.glance dt{font:600 11.5px/1.4 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0 0 6px}
.glance dd{margin:0;font-weight:550;font-size:15px}
/* Each card spans the same six rows (subgrid), so logos, lines, headlines,
   badges and buttons line up across the three cards. */
.tools{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(6,auto);border-bottom:1px solid var(--line)}
.tool{position:relative;display:grid;grid-row:span 6;grid-template-rows:subgrid;row-gap:14px;align-content:start;padding:34px 32px 32px;border-right:1px solid var(--line);--hl:color-mix(in srgb,var(--accent) 26%,transparent)}
html[data-color="dark"] .tool{--hl:color-mix(in srgb,var(--accent-hi) 30%,transparent)}
.tool:last-child{border-right:0}
.tool::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--ramp)}
/* The mark + wordmark row is exactly as wide as the line beneath it: the grid
   takes the role line's width, and the row (a size container) scales its
   images in cqw, from per-tool sizes worked out in build_home(). */
.tool .ident{display:grid;grid-row:span 2;grid-template-rows:subgrid;row-gap:14px;width:fit-content;max-width:100%}
.tool .marks{align-self:center}
.tool .role{align-self:start}
.tool .marks{width:0;min-width:100%;container-type:inline-size;display:flex;align-items:center;text-decoration:none}
.tool .mark{height:var(--mh);width:auto;flex:none}
.tool .word{height:var(--wh);width:auto;margin-left:var(--g);flex:none}
.tool .role{display:flex;align-items:center;gap:8px;font:600 12px/1.4 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.tool .role img{width:22px;height:22px}
.tool h3{font-size:24px;line-height:1.15;letter-spacing:-.02em;margin:4px 0 0;font-weight:680}
.tool h3 .hl{background:linear-gradient(transparent 62%,var(--hl) 62%)}
.tool p{margin:0;color:var(--muted);font-size:15px}
.tool .meta{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.tool .actions{align-self:start}
.tool .btn{padding:9px 14px;font-size:14px}
.tool .btn.primary{background:var(--accent);border-color:var(--accent)}
.tool .btn svg{width:15px;height:15px}
.figs{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:1px solid var(--line)}
.figs a{display:block;text-decoration:none;border-right:1px solid var(--line)}
.figs a:last-child{border-right:0}
.figs .img{position:relative;aspect-ratio:16/10;background:#16181c;overflow:hidden}
.figs .img img{width:100%;height:100%;object-fit:cover;transition:transform .4s ease}
.figs a:hover .img img{transform:scale(1.03)}
.figs figcaption{padding:12px 20px}
html[data-color="dark"] .figs .img{background:#1f2023}
/* A figure shown whole (its heat scale sits in a corner): letterboxed on the capture's own background. */
.figs .img.whole,html[data-color="dark"] .figs .img.whole{background:#272735}
.figs .img.whole img{object-fit:contain}
@media (max-width:900px){.glance{grid-template-columns:1fr 1fr}.glance div:nth-child(2){border-right:0}.tools,.figs{grid-template-columns:1fr}.tool,.figs a{border-right:0;border-bottom:1px solid var(--line)}}
"""

RELEASE_JS = r"""<script>
  /* Latest release badges: ask GitHub for each repo's latest (non-pre)
     release, so a new release shows here without editing the page. Cached
     for the visit (GitHub allows 60 unauthenticated calls an hour per IP);
     if the call fails the badge simply stays hidden. */
  document.querySelectorAll('.pill.version[data-repo]').forEach(async (el) => {
    const repo = el.dataset.repo, key = 'release:' + repo;
    let rel = null;
    try { rel = JSON.parse(sessionStorage.getItem(key)); } catch (e) {}
    if (!rel) {
      try {
        const r = await fetch('https://api.github.com/repos/' + repo + '/releases/latest',
                              { headers: { Accept: 'application/vnd.github+json' } });
        if (!r.ok) return;
        const j = await r.json();
        rel = { tag: j.tag_name, url: j.html_url };
        try { sessionStorage.setItem(key, JSON.stringify(rel)); } catch (e) {}
      } catch (e) { return; }
    }
    if (!rel || !rel.tag) return;
    el.textContent = rel.tag;
    el.href = rel.url;
    el.title = 'Latest release on GitHub';
    el.hidden = false;
  });
</script>"""


# Image aspect ratios (width / height) of each tool's mark and wordmark files.
MARK_AR = {"fypa": 476 / 417, "fysa": 1.0, "fyta": 1.0}
# FYSA and FYTA wordmarks share FYPA's canvas (make_wordmarks.py).
WORD_AR = {"fypa": 997 / 253, "fysa": 997 / 253, "fyta": 997 / 253}


def ident_vars(k):
    """Mark height, gap and wordmark height as % of the row's width (cqw), keeping
    the earlier proportions (mark 76 px, FYPA's fangs 62 px; gap 18; wordmark 30)."""
    mh = 62 if k == "fypa" else 76
    gap, wh = 18, 30
    total = mh * MARK_AR[k] + gap + wh * WORD_AR[k]
    f = 100 / total
    return f"--mh:{mh * f:.3f}cqw;--g:{gap * f:.3f}cqw;--wh:{wh * f:.3f}cqw"


def build_home():
    copper = {"accent": "#B87333", "bright": "#DE7A36", "ramp": ["#A3501C", "#CC6A2A", "#E8843F", "#F6A86A"]}
    root_vars = style_vars(copper)
    cols = []
    for k in ORDER:
        t = TOOLS[k]
        name = t["name"]
        second = (f'<a class="btn ghost" href="{t["cta"][1]}">{MAIL_SVG}Request access</a>'
                  if t["status"][1] == "early" else
                  f'<a class="btn ghost" href="https://github.com/anarthrous-eda/{name}">{GH_SVG}GitHub</a>')
        cols.append(f'''<article class="tool" id="{k}" style="{style_vars(t)}">
  <div class="ident">
  <a class="marks" href="{k}/" aria-label="{name} {t["role"]}" style="{ident_vars(k)}">
    <img class="mark {k}" src="{t["mark"][3:]}" alt="">
    <img class="word on-light" src="{t["word"][3:]}" alt="{name}"><img class="word on-dark" src="{t["word_dark"][3:]}" alt="{name}">
  </a>
  <span class="role"><img src="{t["icon"][3:]}" alt="">{t["expansion"]}</span>
  </div>
  <h3>{t["head_a"]} <span class="hl">{t["head_em"]}</span>{" " + t["head_b"] if t["head_b"] else ""}</h3>
  <p>{HOME[k]}</p>
  <div class="meta">{status_pill(t)}{version_pill(t)}</div>
  <div class="meta actions">
    <a class="btn primary" href="{k}/">Overview {ARROW}</a>
    {second}
  </div>
</article>''')
    figs = "".join(f'''<a href="{k}/"><figure style="margin:0"><div class="img{' whole' if whole else ''}">{tag(kind)}<img src="{img}" alt="" loading="lazy"></div>
<figcaption><span><b>FIG. {i + 1}</b> &mdash; {cap}</span></figcaption></figure></a>''' for i, (k, img, kind, cap, whole) in enumerate(HOME_FIGS))
    nav_tools = "".join(f'<a class="l tool-link" href="{k}/" style="color:{TOOLS[k]["accent"]}">{TOOLS[k]["name"]}</a>'
                        for k in ORDER)
    return f'''<!doctype html>
<html lang="en-GB" style="{root_vars}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Copperhead PCB Analysis Suite - Anarthrous EDA</title>
<meta name="description" content="Copperhead PCB Analysis Suite: open-source PCB power, signal and thermal analysis tools from Anarthrous EDA.">
<link rel="icon" href="assets/copperhead-gem.svg" type="image/svg+xml">{THEME_HEAD}
<style>{SHARED_CSS}{B_CSS}{B2_CSS}{HOME_CSS}</style>
{transient_player.styles("assets/docs/fysa/")}
</head>
<body>
<div class="frame">
<div class="ramp"></div>
<header class="nav">
  <a class="brand" href="./"><img src="assets/copperhead-gem.svg" alt="">ANARTHROUS EDA</a>
  <span class="sp"></span>
  {nav_tools}
  <a class="btn ghost sm" href="https://github.com/anarthrous-eda">{GH_SVG}GitHub</a>
  {TOGGLE}
</header>

<section class="top">
  <p class="eyebrow">ANARTHROUS EDA</p>
  <h1 class="lockup">
    <img class="gem" src="assets/copperhead-gem.svg" alt="">
    <img class="wordmark on-light" src="assets/copperhead-wordmark.svg" alt="Copperhead PCB Analysis Suite">
    <img class="wordmark on-dark" src="assets/copperhead-wordmark-dark.svg" alt="Copperhead PCB Analysis Suite">
  </h1>
  <hr class="divider">
  <p class="lede">Open-source PCB analysis tools for power integrity, signal integrity and thermal design.</p>
  <div class="imports" aria-label="Supported imports"><span class="label">Imports designs from</span><span class="chip">Altium</span><span class="chip">KiCad</span><span class="chip">Gerber</span></div>
</section>

<dl class="glance">
  <div><dt>Tools</dt><dd>Power, signal and thermal</dd></div>
  <div><dt>Method</dt><dd>Finite-element solvers</dd></div>
  <div><dt>Validation</dt><dd>Published, against closed-form results</dd></div>
  <div><dt>Runs on</dt><dd>Windows; Linux and macOS from source</dd></div>
</dl>

<div class="sec-h" id="tools"><span>01</span>The tools<i></i></div>
<section class="tools">{"".join(cols)}</section>

<div class="sec-h"><span>02</span>Signal integrity tutorial<i></i></div>
{transient_player.feature("", home=True)}

<div class="sec-h"><span>03</span>Figures<i></i></div>
<section class="figs">{figs}</section>

<footer><span>&copy; 2026 Anarthrous EDA</span><span>Copperhead PCB Analysis Suite</span><a href="https://github.com/anarthrous-eda">github.com/anarthrous-eda</a></footer>
</div>
{THEME_JS}
{RELEASE_JS}
{LOCAL_LINKS_JS}
</body>
</html>
'''


IMG_SRC = os.path.join(REPO, "mockups", "img")
IMG_OUT = os.path.join(REPO, "assets", "tools")


def site_images(html):
    """Point a live page at assets/tools/, as WebP for the raster figures."""
    html = re.sub(r'(src|href)="img/([\w.-]+)\.png"', r'\1="../assets/tools/\2.webp"', html)
    return html.replace('src="img/', 'src="../assets/tools/')


def export_images(pages):
    """Copy the figures the live pages use from mockups/img into assets/tools/ (PNG -> WebP)."""
    import shutil
    from PIL import Image
    os.makedirs(IMG_OUT, exist_ok=True)
    used = sorted(set(n for h in pages for n in re.findall(r'(?:src|href)="img/([\w.-]+)"', h)))
    for name in used:
        src = os.path.join(IMG_SRC, name)
        if name.endswith(".png"):
            dst = os.path.join(IMG_OUT, name[:-4] + ".webp")
            Image.open(src).convert("RGB").save(dst, "WEBP", quality=88, method=6)
        else:
            dst = os.path.join(IMG_OUT, name)
            shutil.copyfile(src, dst)
        print("image", os.path.relpath(dst, REPO), os.path.getsize(dst) // 1024, "KB")


def build_mockups():
    os.makedirs(OUT, exist_ok=True)
    builders = {"a": build_a, "b": build_b, "c": build_c}
    for d, fn in builders.items():
        for k in ORDER:
            path = os.path.join(OUT, f"{d}-{k}.html")
            with open(path, "w", encoding="utf-8") as f:
                f.write(fn(k))
            print("wrote", path)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_index())
    print("wrote index.html")


def build_site(images=False):
    global SITE
    SITE = True
    pages = {k: build_b(k) for k in ORDER}
    SITE = False
    if images:
        export_images(pages.values())
    with open(os.path.join(REPO, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_home())
    print("wrote index.html")
    for k, html in pages.items():
        os.makedirs(os.path.join(REPO, k), exist_ok=True)
        path = os.path.join(REPO, k, "index.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(site_images(html))
        print("wrote", os.path.relpath(path, REPO))


if __name__ == "__main__":
    if "--mockups" in sys.argv:
        build_mockups()
    else:
        build_site(images="--images" in sys.argv)
