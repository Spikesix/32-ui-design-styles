"""Offline catalog, exact palette export, contrast check and HTML examples.

Python 3.9+, standard library only. Source profiles and authored recipes stay
separate. Run with --help. No network, credentials or installation required.
"""
import argparse
import html
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
CATALOG = json.loads((BASE / 'references/catalog.json').read_text(encoding='utf-8'))
RECIPES = {x['id']: x for x in json.loads(
    (BASE / 'references/implementation-recipes.json').read_text(encoding='utf-8'))['recipes']}


def resolve(value):
    q = str(value).lower().strip()
    hits = [p for p in CATALOG['styles'] if q == str(p['id']) or
            q == f"{p['id']:02}" or q == p['slug'] or q == p['name'].lower()]
    if not hits:
        hits = [p for p in CATALOG['styles'] if q in p['name'].lower() or q in p['slug']]
    if len(hits) != 1:
        raise ValueError('Choose one style by number or unique name. Matches: ' +
                         ', '.join(f"{p['id']:02} {p['name']}" for p in hits))
    return hits[0]


def luminance(color):
    if not re.fullmatch(r'#[\da-fA-F]{6}', color):
        raise ValueError('Color must be #RRGGBB.')
    rgb = [int(color[i:i+2], 16)/255 for i in (1, 3, 5)]
    linear = [c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in rgb]
    return sum(c*w for c, w in zip(linear, [.2126, .7152, .0722]))


def contrast(a, b):
    low, high = sorted([luminance(a), luminance(b)])
    return (high+.05)/(low+.05)


def on_color(background):
    return max(['#000000', '#FFFFFF'], key=lambda x: contrast(x, background))


def tokens(profile, palette):
    source = profile['palettes'][palette]
    recipe = RECIPES[profile['id']]
    return {
        'style': profile['name'], 'style_id': profile['id'], 'palette': palette,
        'palette_name': source['name'], 'source_pdf_page': profile['source_pdf_page'],
        'source_roles': source['roles'],
        'source_text_on_background_ratio': source['text_on_background_printed'],
        'authored_tokens': {
            'on-primary': on_color(source['roles']['primary']),
            'on-accent': on_color(source['roles']['accent']),
            'font-body': recipe['font'], 'font-display': recipe['display'],
            'space-base': f"{recipe['base']}px", 'space-gap': f"{recipe['gap']}px",
            'space-section': f"{recipe['section']}px", 'radius': f"{recipe['radius']}px",
            'border-width': f"{recipe['border']}px", 'motion-duration': f"{recipe['motion_ms']}ms",
        },
        'note': 'Only source_roles are exact handbook swatches. Other tokens are authored implementation choices. '
                'Text/BG does not certify controls, composited surfaces or overall WCAG compliance.',
    }


def css_tokens(profile, palette):
    t = tokens(profile, palette)
    lines = [f"/* {t['style']} — {palette}: {t['palette_name']}; PDF {t['source_pdf_page']} */", ':root {',
             '  /* Exact handbook roles */']
    lines += [f'  --{key}: {value};' for key, value in t['source_roles'].items()]
    lines += ['  /* Authored implementation tokens */']
    lines += [f'  --{key}: {value};' for key, value in t['authored_tokens'].items()]
    return '\n'.join(lines+['}'])


CSS = r'''
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--background);color:var(--text);font-family:var(--font-body);font-size:16px;line-height:1.55}button,input,select,textarea{font:inherit}button,a,input,select,summary{touch-action:manipulation}button{cursor:pointer}button:disabled{cursor:not-allowed;opacity:.62}a{color:inherit;text-underline-offset:4px}button,a,input,select,summary{transition:background var(--motion-duration),transform var(--motion-duration),box-shadow var(--motion-duration)}:focus-visible{outline:3px solid var(--text);outline-offset:4px}h1,h2,h3,p{margin:0}h1,h2,h3{font-family:var(--font-display);line-height:1.1;overflow-wrap:break-word;word-break:normal}h1{font-size:clamp(2.4rem,6vw,5.5rem);font-weight:750;max-width:16ch;letter-spacing:-.04em}h2{font-size:clamp(1.5rem,3vw,2.4rem)}h3{font-size:1.1rem}p{max-width:65ch}svg{max-width:100%;display:block}button,.button{min-height:44px;border:var(--border-width) solid var(--text);border-radius:var(--radius);padding:10px 18px;background:var(--surface);color:var(--text);font-weight:650;text-decoration:none;display:inline-flex;align-items:center;justify-content:center;gap:8px}button:hover,.button:hover{box-shadow:0 0 0 1px var(--text)}button:active,.button:active{transform:translateY(1px)}.primary{background:var(--primary);color:var(--on-primary);border-color:var(--text)}.tertiary{background:transparent;border-color:transparent;text-decoration:underline}.eyebrow{text-transform:uppercase;letter-spacing:.14em;font-size:.72rem;font-weight:750}.muted{opacity:.82}.small{font-size:.82rem}.skip{position:absolute;top:-100px;left:16px;z-index:10;padding:12px;background:var(--surface)}.skip:focus{top:10px}.page{max-width:1440px;margin:auto;padding:24px clamp(20px,5vw,80px) 64px}.masthead{display:flex;align-items:center;justify-content:space-between;gap:20px;border-bottom:1px solid var(--text);padding-bottom:20px}.brand{font-family:var(--font-display);font-size:1.4rem;font-weight:800;text-decoration:none}.header-actions{display:flex;align-items:center;gap:12px;flex-wrap:wrap}.header-actions label{display:flex;align-items:center;gap:8px}.header-actions select{min-height:44px}.shell{display:grid;grid-template-columns:180px minmax(0,1fr);gap:var(--space-gap);padding-top:32px}.nav{display:flex;flex-direction:column;gap:6px}.nav a{padding:12px;text-decoration:none;border:1px solid transparent;border-radius:var(--radius)}.nav a[aria-current=page]{border-color:var(--text);background:var(--surface);font-weight:700}.main{min-width:0}.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(240px,.8fr);gap:var(--space-gap);align-items:center;padding:24px 0 var(--space-gap)}.hero-copy{display:grid;justify-items:start;gap:20px}.art{background:var(--surface);border:var(--border-width) solid var(--text);border-radius:var(--radius);overflow:hidden;min-width:0;position:relative}.art svg{width:100%;height:100%;min-height:240px}.metric{display:flex;align-items:center;justify-content:space-between;gap:16px;background:var(--surface);padding:24px;border:var(--border-width) solid var(--text);border-radius:var(--radius)}.metric strong{font-size:2rem;font-variant-numeric:tabular-nums;letter-spacing:-.04em}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--space-gap);margin-top:var(--space-gap)}.tile,.panel{background:var(--surface);border:var(--border-width) solid var(--text);border-radius:var(--radius);padding:24px;min-width:0}.tile{display:grid;gap:12px;align-content:start}.tile .number{font-size:2rem;font-weight:800;font-variant-numeric:tabular-nums}.row{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:12px 0;border-bottom:1px solid currentColor}.chart{width:100%;height:auto}.chart-label{font-size:.8rem}.badge{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--text);padding:3px 9px;border-radius:var(--radius);font-size:.75rem;width:max-content}.section{margin-top:var(--space-section)}.section-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin-bottom:20px}.quote{font-family:var(--font-display);font-size:clamp(1.5rem,3vw,2.5rem);line-height:1.3;border-left:3px solid var(--primary);padding-left:24px;margin:32px 0}.wide{grid-column:span 2}.full{grid-column:1/-1}.table-wrap{overflow-x:auto}table{width:100%;border-collapse:collapse;min-width:520px;font-size:.9rem}th,td{padding:12px 10px;text-align:left;border-bottom:1px solid var(--text)}th button{padding:4px 6px;min-height:44px;background:transparent;border:0;text-align:left}td:last-child,th:last-child{text-align:right}caption{text-align:left;padding:8px 0}.toolbar{display:flex;gap:12px;align-items:end;flex-wrap:wrap;margin-bottom:16px}.toolbar label{flex:1;min-width:180px}label{display:grid;gap:6px;font-size:.9rem}input:not([type=checkbox]):not([type=radio]),select,textarea{background:var(--background);color:var(--text);border:1px solid var(--text);border-radius:var(--radius);padding:10px 12px;min-height:44px;max-width:100%;width:100%}input[type=checkbox],input[type=radio]{width:20px;height:20px;accent-color:var(--primary)}.check{display:flex;align-items:center;gap:10px;min-height:44px}.lab{border-top:2px solid var(--text);padding-top:32px}.lab-grid{display:grid;grid-template-columns:1fr 1fr;gap:var(--space-gap);margin-top:24px}.stack{display:grid;gap:16px}.inline{display:flex;align-items:center;gap:12px;flex-wrap:wrap}fieldset{border:1px solid var(--text);border-radius:var(--radius);margin:0;padding:16px}legend{padding:0 8px}.notice{background:var(--surface);border:2px solid var(--text);border-left-width:6px;padding:16px;border-radius:var(--radius);margin-top:16px}.notice[hidden], [hidden]{display:none!important}.tablist{display:flex;gap:8px;margin-bottom:16px}.tablist [aria-selected=true]{background:var(--primary);color:var(--on-primary)}.switch-wrap{display:flex;align-items:center;justify-content:space-between;gap:16px}.switch{border:2px solid var(--text);border-radius:100px;width:56px;min-height:32px;padding:3px;justify-content:start;background:var(--background)}.switch::before{content:'';width:20px;height:20px;border-radius:50%;background:var(--text)}.switch[aria-checked=true]{background:var(--primary)}.switch[aria-checked=true]::before{margin-left:auto;background:var(--on-primary)}.tooltip-wrap{position:relative}.tooltip{position:absolute;bottom:110%;left:0;background:var(--text);color:var(--background);border:1px solid var(--text);padding:10px;width:220px;font-size:.8rem;z-index:2;display:none}.tooltip-wrap:hover .tooltip,.tooltip-wrap:focus-within .tooltip{display:block}.swatches{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;margin-top:16px}.swatch{border:1px solid var(--text);padding:12px 8px;min-width:0;font-size:.7rem}.swatch i{display:block;height:32px;border:1px solid var(--text);margin-bottom:8px}.swatch code{font-size:.75rem}.source-note{margin-top:32px;padding-top:24px;border-top:1px solid var(--text);font-size:.8rem;display:grid;gap:12px}.source-note code{overflow-wrap:anywhere}dialog{background:var(--surface);color:var(--text);border:2px solid var(--text);border-radius:var(--radius);max-width:min(520px,calc(100vw - 32px));padding:32px}dialog::backdrop{background:rgb(0 0 0 / .55)}dialog p{margin:16px 0 24px}.toast{position:fixed;bottom:24px;right:24px;max-width:min(440px,calc(100vw - 48px));z-index:5;border:2px solid var(--text);padding:16px;background:var(--surface);border-radius:var(--radius);box-shadow:0 6px 30px rgb(0 0 0 / .2)}pre{white-space:pre-wrap;overflow-wrap:anywhere;max-width:100%;font-size:.8rem}.status{min-height:1.6em}.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}.mini-art{height:100px;overflow:hidden;background:var(--background);border-radius:var(--radius)}.mini-art svg{height:100%;width:100%}.tag{display:inline-block;padding:6px 12px;border:1px solid var(--text);background:var(--accent);color:var(--on-accent);font-size:.75rem;font-weight:700}.range{width:100%;accent-color:var(--primary)}.log{font-family:Consolas,monospace;background:var(--surface);border:1px solid var(--text);padding:24px;line-height:1.9;overflow-wrap:anywhere}.log b{color:var(--text);text-decoration:underline}.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.steps span{padding:12px;border:1px solid var(--text);text-align:center;font-variant-numeric:tabular-nums}
body[data-density=high]{font-size:14px}body[data-density=high] .tile,body[data-density=high] .panel,body[data-density=high] .metric{padding:16px}body[data-density=high] td,body[data-density=high] th{padding-top:6px;padding-bottom:6px}body[data-density=high] h1{font-size:clamp(2rem,4vw,3.8rem)}
body[data-depth=low] .tile,body[data-depth=low] .panel{box-shadow:0 3px 12px rgb(0 0 0 / .07)}body[data-depth=glass] .art,body[data-depth=glass] .metric,body[data-depth=glass] .tile{background:color-mix(in srgb,var(--surface) 90%,transparent);backdrop-filter:blur(20px);border:1px solid var(--text)}body[data-depth=soft] .tile,body[data-depth=soft] .panel,body[data-depth=soft] .metric{box-shadow:9px 9px 22px rgb(0 0 0 / .14),-8px -8px 20px rgb(255 255 255 / .65)}body[data-depth=physical] .panel,body[data-depth=physical] .metric{background:linear-gradient(120deg,var(--surface),var(--background),var(--surface));box-shadow:inset 0 2px 2px rgb(255 255 255 / .7),0 6px 12px rgb(0 0 0 / .3)}body[data-depth=hard] .tile,body[data-depth=hard] button,body[data-depth=hard] .panel{box-shadow:5px 5px 0 var(--text)}body[data-depth=hard] button:active{transform:translate(4px,4px);box-shadow:1px 1px 0 var(--text)}body[data-depth=fluent] .tile{box-shadow:0 2px 4px rgb(0 0 0 / .12)}body[data-depth=chrome] .art{background:linear-gradient(130deg,var(--surface),var(--accent),var(--background));box-shadow:inset 3px 3px 12px rgb(255 255 255 / .8)}body[data-depth=cinematic] .art{box-shadow:0 0 48px color-mix(in srgb,var(--primary) 20%,transparent)}body[data-depth=neon] .primary{box-shadow:0 0 18px color-mix(in srgb,var(--primary) 22%,transparent)}body[data-depth=spatial] .art{box-shadow:16px 24px 40px rgb(0 0 0 / .18);transform:perspective(1200px) rotateY(-3deg)}
body[data-layout=editorial] .shell,body[data-layout=luxury] .shell,body[data-layout=poster] .shell,body[data-layout=swiss] .shell,body[data-layout=collage] .shell,body[data-layout=story] .shell,body[data-layout=illustration] .shell,body[data-layout=sketch] .shell,body[data-layout=memphis] .shell,body[data-layout=retro] .shell,body[data-layout=chrome] .shell,body[data-layout=cinematic] .shell,body[data-layout=spatial] .shell,body[data-layout=mono] .shell{display:block}body:is([data-layout=editorial],[data-layout=luxury],[data-layout=poster],[data-layout=swiss],[data-layout=collage],[data-layout=story],[data-layout=illustration],[data-layout=sketch],[data-layout=memphis],[data-layout=retro],[data-layout=chrome],[data-layout=cinematic],[data-layout=spatial],[data-layout=mono]) .nav{flex-direction:row;border-bottom:1px solid var(--text);padding-bottom:12px;margin-bottom:24px;flex-wrap:wrap}
body[data-layout=editorial] .hero{grid-template-columns:1fr 1.2fr}body[data-layout=editorial] .tile,body[data-layout=luxury] .tile,body[data-layout=swiss] .tile,body[data-layout=mono] .tile{background:transparent;border:0;border-top:1px solid var(--text);padding:24px 0;border-radius:0}body[data-layout=editorial] .art,body[data-layout=luxury] .art{border:0}body[data-layout=swiss] h1{font-weight:900;max-width:11ch;letter-spacing:-.07em}body[data-layout=swiss] .eyebrow{border-top:5px solid var(--primary);padding-top:16px}body[data-layout=swiss] .hero{grid-template-columns:1.25fr 1fr}body[data-layout=poster] .hero{grid-template-columns:1.4fr .6fr;border-bottom:var(--border-width) solid var(--text)}body[data-layout=poster] h1{font-size:clamp(4rem,11vw,10rem);line-height:.9;max-width:10ch}body[data-style="4"] .hero-copy>p:not(.eyebrow){font-weight:700;text-transform:uppercase}body[data-style="18"] .masthead{border:3px solid var(--text);padding:16px}body[data-style="18"] .tag{border:3px solid var(--text)}body[data-layout=dashboard] .hero{grid-template-columns:1.2fr .8fr}body[data-layout=dashboard] .grid{grid-template-columns:repeat(4,minmax(0,1fr))}body[data-layout=dashboard] .tile:last-child{grid-column:span 2}body[data-layout=command] .hero{grid-template-columns:1fr}.command-title::before{content:'> ';color:var(--primary)}body[data-layout=command] .nav a::before{content:'~/';margin-right:8px}body[data-layout=command] h1{letter-spacing:-.05em}body[data-layout=industrial] .metric{border-top:4px solid var(--primary)}body[data-layout=industrial] .hero{grid-template-columns:1fr 1.15fr}body[data-layout=industrial] .tag{text-transform:uppercase}body[data-layout=bento] .grid{grid-template-columns:repeat(4,minmax(0,1fr))}body[data-layout=bento] .tile:first-child{grid-column:span 2;grid-row:span 2;background:var(--primary);color:var(--on-primary)}body[data-layout=bento] .tile:nth-child(2){grid-column:span 2}body[data-layout=bento] .hero{grid-template-columns:1fr .75fr}body[data-layout=controls] .hero{grid-template-columns:1fr .75fr}body[data-layout=controls] .metric strong{border:10px solid var(--accent);border-radius:50%;width:170px;height:170px;display:grid;place-items:center;text-align:center;font-size:1.8rem}body[data-layout=controls] .metric{flex-direction:column;justify-content:center}body[data-layout=collage] .hero{background:var(--accent);color:var(--on-accent);padding:32px;position:relative}body[data-layout=collage] .tag{transform:rotate(-5deg)}body[data-layout=collage] .tile:nth-child(2){transform:rotate(2deg);background:var(--accent);color:var(--on-accent)}body[data-layout=collage] h1{font-size:clamp(3rem,8vw,7rem);text-transform:uppercase}body[data-layout=luxury] .page{padding-left:clamp(24px,8vw,120px);padding-right:clamp(24px,8vw,120px)}body[data-layout=luxury] h1{font-weight:400;font-size:clamp(3rem,7vw,6.5rem)}body[data-layout=luxury] .hero{padding-top:64px;grid-template-columns:1fr 1fr}body[data-layout=luxury] .brand{font-size:1rem;letter-spacing:.24em}body[data-layout=luxury] button{letter-spacing:.08em;font-size:.8rem}body[data-layout=cinematic] .hero,body[data-layout=media] .hero{position:relative;min-height:480px;grid-template-columns:1fr;padding:40px;overflow:hidden;border-radius:var(--radius);border:1px solid var(--text);isolation:isolate}body[data-layout=cinematic] .hero .art,body[data-layout=media] .hero .art{position:absolute;inset:0;z-index:-2;border:0;opacity:.4}body[data-layout=cinematic] .hero::before,body[data-layout=media] .hero::before{content:'';position:absolute;inset:0;background:linear-gradient(90deg,var(--background),color-mix(in srgb,var(--background) 50%,transparent));z-index:-1}body[data-layout=cinematic] .hero-copy,body[data-layout=media] .hero-copy{max-width:70%}body[data-layout=story] .art{border-radius:46% 46% 16px 16px}body[data-layout=story] .tile:first-child{grid-column:span 2}body[data-layout=illustration] .art{border:0;background:transparent}body[data-layout=illustration] h1{max-width:12ch}body[data-layout=sketch] .tile,body[data-layout=sketch] .panel,body[data-layout=sketch] .art{border-radius:3px 9px 4px 12px;transform:rotate(-.3deg)}body[data-layout=sketch] .eyebrow{font-family:var(--font-display);font-size:1rem;letter-spacing:0;text-transform:none;text-decoration:underline wavy var(--primary)}body[data-layout=playful] .hero h1{font-weight:900;letter-spacing:-.03em}body[data-layout=playful] .primary{min-height:56px;padding:14px 28px;font-size:1.05rem}body[data-layout=playful] .tile .number{font-size:2.7rem}body[data-layout=memphis] .hero{border-bottom:8px solid var(--primary)}body[data-layout=memphis] h1{font-size:clamp(3rem,7vw,7rem);line-height:.95}body[data-layout=memphis] .tile:nth-child(2){background:var(--accent);color:var(--on-accent)}body[data-layout=retro] .page{border-left:8px double var(--text);border-right:8px double var(--text)}body[data-layout=retro] .hero{border-bottom:3px double var(--text)}body[data-layout=retro] h1{letter-spacing:.01em;text-transform:uppercase}body[data-layout=retro] .eyebrow{font-family:Georgia,serif;font-style:italic;letter-spacing:.02em}body[data-layout=chrome] .brand{font-style:italic;letter-spacing:-.1em;font-size:2rem}body[data-layout=chrome] .hero{border-radius:36px;background:linear-gradient(130deg,var(--surface),var(--background));padding:32px}body[data-layout=chrome] h1{font-style:italic;text-transform:uppercase}body[data-layout=hud] .art{background-image:linear-gradient(var(--surface) 1px,transparent 1px),linear-gradient(90deg,var(--surface) 1px,transparent 1px);background-size:20px 20px}body[data-layout=hud] h1{text-transform:uppercase;letter-spacing:.03em}body[data-layout=hud] .metric{border-left:5px solid var(--primary)}body[data-layout=spatial] .hero{grid-template-columns:.7fr 1.3fr}body[data-layout=spatial] .art{min-height:400px}body[data-layout=mono] .hero{grid-template-columns:1fr 1fr}body[data-layout=mono] .tag{background:var(--surface);color:var(--text);border-style:double;border-width:3px}body[data-style="10"] .metric{border:1px solid var(--text);background:var(--accent);color:var(--on-accent)}body[data-style="19"] .tile:nth-child(2){background:var(--accent);color:var(--on-accent)}
@media(max-width:900px){.shell{grid-template-columns:140px minmax(0,1fr)}.hero{grid-template-columns:1fr!important}.hero .art{max-height:380px}.grid{grid-template-columns:repeat(2,minmax(0,1fr))!important}.grid .tile:last-child{grid-column:auto!important}.lab-grid{grid-template-columns:1fr}.header-actions{justify-content:flex-end}.wide{grid-column:span 2}}
@media(max-width:600px){.page{padding:16px 20px 48px!important}.masthead{align-items:start;flex-direction:column}.header-actions{width:100%;justify-content:space-between}.shell{display:block;padding-top:20px}.nav{flex-direction:row;flex-wrap:wrap;margin-bottom:20px;gap:4px}.nav a{padding:10px;font-size:.8rem}.hero{padding:16px 0 24px;gap:24px}h1{font-size:clamp(2.4rem,12vw,4rem)}.grid{grid-template-columns:1fr!important}.grid .tile{grid-column:auto!important;grid-row:auto!important}.wide{grid-column:auto}.hero-copy{gap:16px}.metric{padding:20px}.section-head{align-items:start;flex-direction:column}.swatches{grid-template-columns:repeat(3,minmax(0,1fr))}.swatch code{font-size:.68rem}body[data-layout=cinematic] .hero,body[data-layout=media] .hero{padding:24px;min-height:440px}body[data-layout=cinematic] .hero-copy,body[data-layout=media] .hero-copy{max-width:100%}body[data-layout=collage] .hero,body[data-layout=chrome] .hero{padding:24px}body[data-depth=spatial] .art{transform:none;min-height:250px}.steps{grid-template-columns:repeat(2,1fr)}dialog{padding:24px}body[data-layout=poster] h1{font-size:clamp(3.8rem,16vw,6rem)}.toast{right:16px;bottom:16px;max-width:calc(100vw - 32px)}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}.art{transform:none!important}}
@media(forced-colors:active){button,.tile,.panel,.metric,.art{border:1px solid CanvasText!important}.primary,[aria-selected=true]{forced-color-adjust:auto}.swatch i{forced-color-adjust:none}}
'''


def scene(profile, recipe):
    """Self-contained authored SVG art, purposefully different across styles."""
    n = profile['id']
    start = '<svg viewBox="0 0 600 420" role="img" aria-label="Authored illustrative scene; not source photography" xmlns="http://www.w3.org/2000/svg">'
    if n in [2, 3, 21, 31]:
        if n == 21:
            content = '<path d="M260 0h80v420h-80z" fill="var(--primary)"/><circle cx="300" cy="210" r="133" fill="var(--accent)" stroke="var(--text)" stroke-width="3"/><circle cx="300" cy="210" r="112" fill="var(--surface)" stroke="var(--text)"/><path d="M300 132v78l62 36" stroke="var(--text)" stroke-width="7" fill="none"/>'
        else:
            content = '<path d="M0 270L290 140 600 245V420H0Z" fill="var(--accent)"/><path d="M80 115L365 55 535 145 245 208Z" fill="var(--primary)"/><path d="M80 115v230l165 75V208Z" fill="var(--surface)" stroke="var(--text)"/><path d="M245 208l290-63v195l-290 80Z" fill="var(--background)" stroke="var(--text)"/><path d="M284 227l92-20v124l-92 27Z" fill="var(--primary)"/><path d="M400 201l92-20v116l-92 27Z" fill="var(--text)" opacity=".7"/>'
    elif n in [12, 14, 22, 28]:
        content = '<circle cx="455" cy="98" r="45" fill="var(--accent)"/><path d="M0 350L145 110 250 260 370 70 600 350V420H0Z" fill="var(--primary)"/><path d="M0 390L200 250 310 355 440 210 600 340V420H0Z" fill="var(--accent)"/><path d="M180 420l95-100 65 100" fill="var(--surface)"/>'
    elif n in [23, 24, 25]:
        content = '<ellipse cx="290" cy="375" rx="170" ry="25" fill="var(--accent)"/><path d="M240 280h120l-20 100h-80z" fill="var(--primary)"/><path d="M300 295V90" stroke="var(--text)" stroke-width="8"/><path d="M300 200Q150 40 130 165Q160 265 300 230M300 150Q460 0 470 140Q430 235 300 190M300 290Q140 160 140 260Q180 340 300 310" fill="var(--accent)" stroke="var(--text)" stroke-width="2"/>'
    elif n in [19, 26]:
        content = '<circle cx="300" cy="210" r="125" fill="var(--primary)" stroke="var(--text)" stroke-width="4"/><circle cx="255" cy="180" r="13" fill="var(--on-primary)"/><circle cx="345" cy="180" r="13" fill="var(--on-primary)"/><path d="M245 235Q300 310 355 235" fill="none" stroke="var(--on-primary)" stroke-width="10" stroke-linecap="round"/><path d="M150 130l-50-40M450 125l50-45M180 340l-40 35M415 340l45 35" stroke="var(--accent)" stroke-width="16" stroke-linecap="round"/>'
    elif n in [8, 13, 30]:
        content = '<path d="M80 90H220V210H390V340H520" fill="none" stroke="var(--primary)" stroke-width="12"/><path d="M40 360H180V280H450V80H560" fill="none" stroke="var(--accent)" stroke-width="5"/>'
        content += ''.join(f'<rect x="{x}" y="{y}" width="70" height="60" fill="var(--surface)" stroke="var(--text)" stroke-width="2"/><circle cx="{x+35}" cy="{y+30}" r="12" fill="var(--primary)"/>' for x,y in [(45,60),(185,180),(355,310),(415,50)])
    elif n in [16, 15]:
        content = '<circle cx="300" cy="220" r="120" fill="var(--accent)" stroke="var(--text)" stroke-width="3"/><circle cx="300" cy="220" r="91" fill="var(--surface)" stroke="var(--text)"/><path d="M300 135v75" stroke="var(--primary)" stroke-width="10" stroke-linecap="round"/><path d="M90 80h120v50H90zM390 80h120v50H390z" fill="var(--background)" stroke="var(--text)"/><path d="M105 116l70-25M405 116l70-25" stroke="var(--primary)" stroke-width="5"/>'
    elif n == 10:
        content = '<circle cx="300" cy="210" r="160" fill="var(--surface)" stroke="var(--text)" stroke-width="3"/><circle cx="300" cy="210" r="128" fill="var(--accent)"/>'
        content += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="42" ry="24" transform="rotate({angle} {x} {y})" fill="var(--primary)" stroke="var(--text)" stroke-width="2"/>' for x,y,angle in [(240,160,30),(340,150,-20),(220,240,-40),(340,250,40),(295,210,0)])
    elif n == 11:
        content = '<path d="M85 100h160l35 40h235v205H85Z" fill="var(--accent)" stroke="var(--text)" stroke-width="3"/><rect x="180" y="80" width="190" height="255" fill="var(--surface)" stroke="var(--text)" stroke-width="3"/><path d="M215 135h120M215 175h120M215 215h80" stroke="var(--text)" stroke-width="6"/><circle cx="420" cy="300" r="65" fill="var(--primary)"/><path d="M390 300l20 20 40-45" stroke="var(--on-primary)" stroke-width="8" fill="none"/>'
    elif n == 29:
        content = '<defs><linearGradient id="metal"><stop stop-color="var(--text)"/><stop offset=".3" stop-color="var(--surface)"/><stop offset=".5" stop-color="var(--accent)"/><stop offset=".7" stop-color="var(--surface)"/><stop offset="1" stop-color="var(--primary)"/></linearGradient></defs><path d="M160 170h280l30 200H130z" fill="url(#metal)" stroke="var(--text)" stroke-width="3"/><path d="M210 190V130a90 90 0 01180 0v60" fill="none" stroke="url(#metal)" stroke-width="22"/><circle cx="460" cy="90" r="25" fill="var(--primary)"/>'
    elif n in [4, 18, 20, 27]:
        content = '<rect x="55" y="45" width="220" height="220" fill="var(--primary)"/><circle cx="380" cy="155" r="105" fill="var(--accent)"/><path d="M340 260l140 140H200Z" fill="var(--text)"/><path d="M50 330h100M50 350h100M50 370h100" stroke="var(--text)" stroke-width="8"/>'
    else:
        content = '<circle cx="300" cy="210" r="125" fill="none" stroke="var(--accent)" stroke-width="28"/><path d="M300 85a125 125 0 01108 187" fill="none" stroke="var(--primary)" stroke-width="28"/><rect x="248" y="174" width="104" height="72" rx="8" fill="var(--surface)" stroke="var(--text)" stroke-width="2"/><path d="M275 211h50" stroke="var(--text)" stroke-width="7"/>'
    return start + '<rect width="600" height="420" fill="var(--background)"/>' + content + '</svg>'


def chart():
    return '''<svg class="chart" viewBox="0 0 600 220" role="img" aria-labelledby="chartTitle chartDesc"><title id="chartTitle">Illustrative activity, Monday to Friday</title><desc id="chartDesc">Completed tasks: Monday 12, Tuesday 18, Wednesday 14, Thursday 26, Friday 31. Fictional demonstration data.</desc><path d="M45 20V180H570M45 130H570M45 80H570M45 30H570" fill="none" stroke="var(--text)" opacity=".35"/><polyline points="60,120 180,90 300,110 420,50 550,25" fill="none" stroke="var(--primary)" stroke-width="4"/><g fill="var(--text)" font-size="14"><text x="6" y="185">0</text><text x="2" y="135">10</text><text x="2" y="85">20</text><text x="2" y="35">30</text><text x="48" y="210">Mon</text><text x="164" y="210">Tue</text><text x="284" y="210">Wed</text><text x="402" y="210">Thu</text><text x="530" y="210">Fri</text></g></svg>'''


def core_content(profile, recipe):
    c = recipe['content']
    e = html.escape
    art = scene(profile, recipe)
    copy = f'''<div class="hero-copy"><p class="eyebrow">{e(c['brand'])} / a considered interface</p><h1 class="{'command-title' if recipe['layout']=='command' else ''}">{e(c['title'])}</h1><p>{e(c['subtitle'])}</p><button class="primary" data-action="preview">{e(c['action'])} <span aria-hidden="true">↗</span></button><span class="badge">○ Illustrative content</span></div>'''
    hero = f'<section class="hero" aria-label="Featured content">{copy}<div class="art">{art}</div></section>'
    metric = f'<div class="metric"><span>{e(c["metric"])}</span><strong>{e(c["value"])}</strong><span class="badge">✓ Demo state</span></div>'
    tiles = ''.join(f'<article class="tile"><span class="eyebrow">{i+1:02} / Featured</span><h3>{e(item)}</h3><p class="small">A focused view with clear hierarchy and an explicit next action.</p><button class="tertiary" data-action="detail" data-name="{e(item)}">Open details →</button></article>' for i,item in enumerate(c['items']))
    layout = recipe['layout']
    if layout == 'command':
        hero = f'<section class="hero" aria-label="Console overview">{copy}</section>'
        return hero+metric+'''<div class="section log" aria-label="Illustrative deployment log"><p><b>$ deploy preview --environment demo</b></p><p>✓ Configuration validated</p><p>✓ Assets prepared</p><p>✓ Preview ready — no real deployment performed</p><p>&gt; Waiting for your next command…</p></div>'''+f'<div class="grid">{tiles}</div>'
    if layout == 'dashboard':
        heading = f'<section class="hero" aria-label="Analytics overview">{copy}</section>'
        kpis = ''.join(f'<article class="tile"><span class="eyebrow">{label}</span><strong class="number">{value}</strong><span class="badge">{state}</span></article>' for label,value,state in [('Requests','2.48M','↑ 12% demo'),('P95 latency','184 ms','↓ 8% demo'),('Error rate','0.42%','↓ 0.1 pp demo'),('Availability','99.97%','✓ Within demo target')])
        return heading+f'<div class="grid">{kpis}</div><div class="grid"><article class="tile wide"><h3>Activity / completed tasks</h3>{chart()}<p class="small">Units: tasks. Fictional demonstration values, independent of the request metrics above.</p></article><article class="tile wide"><h3>Service health</h3>'+''.join(f'<div class="row"><span>{e(item)}</span><span class="badge">✓ Healthy</span></div>' for item in c['items'])+'</article></div>'
    if layout in ['industrial','hud']:
        return hero+metric+f'<div class="grid"><article class="tile wide"><h3>Activity / completed tasks</h3>{chart()}<p class="small">Units: tasks. Fictional values; full data in chart description.</p></article>{tiles}</div>'
    if layout in ['controls','spatial']:
        return hero+metric+'''<div class="section panel"><label for="scene-value">Control preview <output id="scene-output">35</output></label><input class="range" type="range" id="scene-value" min="0" max="100" value="35" aria-describedby="scene-help"><p id="scene-help" class="small">Local demonstration control; no device is connected.</p></div>'''+f'<div class="grid">{tiles}</div>'
    if layout in ['editorial','luxury','story','illustration','sketch','retro','mono']:
        return hero+f'<blockquote class="quote">{e(c["subtitle"])}<footer class="small">An authored demonstration of {e(profile["name"])}.</footer></blockquote>'+metric+f'<div class="grid">{tiles}</div>'
    if layout == 'bento':
        return hero+f'<div class="grid"><article class="tile"><p class="eyebrow">{e(c["metric"])}</p><strong class="number">{e(c["value"])}</strong><p>One dominant module establishes the reading order.</p></article>{tiles}<article class="tile wide"><h3>Your activity</h3>{chart()}</article></div>'
    if layout in ['collage','memphis','chrome','poster','swiss','cinematic','media','playful']:
        return hero+metric+f'<div class="grid">{tiles}</div>'
    return hero+metric+f'<div class="grid">{tiles}</div>'


LAB = r'''
<section class="section lab" id="components" aria-labelledby="lab-title"><p class="eyebrow">Component laboratory</p><h2 id="lab-title">Test the difficult states.</h2><p class="small">Teaching controls for this example. Adapt the useful components and remove this laboratory from a real product.</p>
<div class="lab-grid"><div class="stack"><div class="panel stack"><h3>Fields and feedback</h3><form id="demo-form" class="stack" novalidate><label for="project-name">Project name (required)<input id="project-name" name="project" required value="Sample project" aria-describedby="name-help form-error"></label><p id="name-help" class="small">Enter at least three characters. Your text stays in place if validation fails.</p><label for="project-priority">Priority<select id="project-priority" name="priority"><option>Normal</option><option>High</option><option>Low</option></select></label><label class="check"><input type="checkbox" name="updates" checked> Send local preview updates</label><fieldset><legend>Preview scope</legend><label class="check"><input type="radio" name="scope" value="page" checked> This page</label><label class="check"><input type="radio" name="scope" value="system"> Whole system</label></fieldset><div id="form-error" class="notice" role="alert" hidden></div><div class="inline"><button class="primary" type="submit" id="save-button">Save preview</button><button type="button" id="reset-button">Reset</button><button type="button" class="tertiary" data-action="detail" data-name="Preview guide">Read guide</button></div><p id="save-status" class="status small" role="status" aria-live="polite"></p></form><button disabled>Unavailable action — disabled</button><div class="switch-wrap"><span id="switch-label">Preview notifications</span><button class="switch" type="button" role="switch" aria-checked="true" aria-labelledby="switch-label" id="notify-switch"></button></div><span class="tooltip-wrap"><button type="button" aria-describedby="tip">Focus for help</button><span class="tooltip" role="tooltip" id="tip">Help is available on keyboard focus and pointer hover.</span></span></div></div>
<div class="stack"><div class="panel"><div class="tablist" role="tablist" aria-label="Preview views"><button id="tab-overview" role="tab" aria-selected="true" aria-controls="panel-overview">Overview</button><button id="tab-activity" role="tab" aria-selected="false" aria-controls="panel-activity" tabindex="-1">Activity</button></div><div id="panel-overview" role="tabpanel" aria-labelledby="tab-overview" tabindex="0"><h3>One coherent system</h3><p>Tokens, geometry, type and interaction rules work together. Palette switching keeps these rules stable.</p></div><div id="panel-activity" role="tabpanel" aria-labelledby="tab-activity" tabindex="0" hidden><h3>Recent activity</h3><p>✓ Example loaded. All activity here is local and illustrative.</p></div></div>
<div class="panel stack"><label for="state-select">Preview a difficult state<select id="state-select"><option value="ready">Ready</option><option value="empty">Empty</option><option value="loading">Loading</option><option value="error">Error</option><option value="permission">Permission denied</option><option value="offline">Offline</option><option value="long">Long content</option></select></label><div id="state-preview" class="notice" role="status" aria-live="polite">✓ Ready. Choose a state to inspect its recovery path.</div><button id="recover-button" type="button" hidden>Return to ready</button></div><div class="panel stack"><h3>Destructive confirmation</h3><p>The dialog below only removes this page’s temporary preview selection.</p><button id="delete-button" type="button">Clear preview selection</button></div></div></div>
<div class="panel section" id="work-list"><div class="section-head"><h3>Work list</h3><span class="small">Demonstration data</span></div><div class="toolbar"><label for="search">Search items<input id="search" type="search" placeholder="Search by title" aria-controls="work-body"></label><label for="filter">Status filter<select id="filter"><option value="all">All statuses</option><option value="Ready">Ready</option><option value="Review">Review</option></select></label><button type="button" id="clear-filter">Clear filters</button></div><p id="filter-status" class="small status" role="status"></p><div class="table-wrap"><table><caption>Current sample work items</caption><thead><tr><th scope="col">Select</th><th scope="col" id="name-heading" aria-sort="none"><button id="sort-button" type="button">Title ↕</button></th><th scope="col">Status</th><th scope="col">Tasks</th></tr></thead><tbody id="work-body"></tbody></table></div><p id="empty-list" class="notice" hidden>No matching items. Clear filters or try a different title.</p><div class="inline" style="margin-top:16px"><span id="selection-status" role="status">0 items selected</span><button id="bulk-button" type="button" disabled>Review selection</button></div></div></section>
<dialog id="confirm-dialog" aria-labelledby="confirm-title" aria-describedby="confirm-description"><h2 id="confirm-title">Clear preview selection?</h2><p id="confirm-description">This only clears checkboxes in this local demonstration. Your form input remains available.</p><div class="inline"><button id="cancel-delete" type="button" autofocus>Keep selection</button><button id="confirm-delete" class="primary" type="button">Clear selection</button></div></dialog><div id="toast" class="toast" role="status" aria-live="polite" hidden></div>
'''


JS = r'''
const root=document.documentElement;
const $=s=>document.querySelector(s);
const PALETTES=__PALETTES__;
const STYLE_NAME=__STYLE_NAME__;
const ITEMS=__ITEMS__;
const labRows=ITEMS.map((name,i)=>({id:i,name,status:i===1?'Review':'Ready',tasks:[12,18,7][i]}));
let selected=new Set(),sortAscending=null,toastTimer;
function luminance(hex){let c=[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4);return c[0]*.2126+c[1]*.7152+c[2]*.0722;}
function contrast(a,b){const v=[luminance(a),luminance(b)].sort((x,y)=>x-y);return(v[1]+.05)/(v[0]+.05);}
function ink(bg){return contrast('#000000',bg)>contrast('#FFFFFF',bg)?'#000000':'#FFFFFF';}
function palette(letter){const p=PALETTES[letter];Object.entries(p.roles).forEach(([k,v])=>root.style.setProperty('--'+k,v));root.style.setProperty('--on-primary',ink(p.roles.primary));root.style.setProperty('--on-accent',ink(p.roles.accent));$('#palette-name').textContent=letter+' · '+p.name;$('#contrast-value').textContent=p.text_on_background_printed.toFixed(1)+':1 (source Text/BG only)';document.querySelectorAll('[data-swatch]').forEach(el=>{const key=el.dataset.swatch;el.querySelector('i').style.background=p.roles[key];el.querySelector('code').textContent=p.roles[key];});$('#token-output').textContent='/* Exact handbook roles: '+STYLE_NAME+' / '+letter+' */\n:root {\n'+Object.entries(p.roles).map(([k,v])=>'  --'+k+': '+v+';').join('\n')+'\n}\n/* Authored on-primary: '+ink(p.roles.primary)+'; on-accent: '+ink(p.roles.accent)+' */';}
$('#palette-select').addEventListener('change',e=>palette(e.target.value));
function toast(message){clearTimeout(toastTimer);$('#toast').textContent=message;$('#toast').hidden=false;toastTimer=setTimeout(()=>{$('#toast').hidden=true;},5000);}
document.querySelectorAll('[data-action]').forEach(b=>b.addEventListener('click',()=>toast(b.dataset.action==='detail'?'Opened local preview: '+b.dataset.name:'✓ Local preview ready. No external action was performed.')));
$('#demo-form').addEventListener('submit',e=>{e.preventDefault();const input=$('#project-name'),err=$('#form-error');if(input.value.trim().length<3){err.hidden=false;err.textContent='! Enter a project name with at least three characters.';input.setAttribute('aria-invalid','true');input.focus();return;}err.hidden=true;input.removeAttribute('aria-invalid');const button=$('#save-button');button.disabled=true;button.setAttribute('aria-busy','true');button.textContent='Saving…';$('#save-status').textContent='◌ Saving local preview…';setTimeout(()=>{button.disabled=false;button.removeAttribute('aria-busy');button.textContent='Save preview';$('#save-status').textContent='✓ Preview saved for this session. No server request was made.';toast('✓ Local preview saved.');},650);});
$('#reset-button').addEventListener('click',()=>{$('#demo-form').reset();$('#form-error').hidden=true;$('#project-name').removeAttribute('aria-invalid');$('#save-status').textContent='Form reset.';});
$('#notify-switch').addEventListener('click',e=>{const next=e.currentTarget.getAttribute('aria-checked')!=='true';e.currentTarget.setAttribute('aria-checked',String(next));toast(next?'✓ Preview notifications enabled.':'○ Preview notifications disabled.');});
const tabs=[...document.querySelectorAll('[role=tab]')];
function selectTab(tab,focus){tabs.forEach(t=>{const active=t===tab;t.setAttribute('aria-selected',String(active));t.tabIndex=active?0:-1;$('#'+t.getAttribute('aria-controls')).hidden=!active;});if(focus)tab.focus();}
tabs.forEach((t,i)=>{t.addEventListener('click',()=>selectTab(t,false));t.addEventListener('keydown',e=>{let j=i;if(e.key==='ArrowRight')j=(i+1)%tabs.length;else if(e.key==='ArrowLeft')j=(i+tabs.length-1)%tabs.length;else if(e.key==='Home')j=0;else if(e.key==='End')j=tabs.length-1;else return;e.preventDefault();selectTab(tabs[j],true);});});
const messages={ready:'✓ Ready. Choose a state to inspect its recovery path.',empty:'○ Nothing here yet. Create your first item to get started.',loading:'◌ Loading preview… The structure stays available while content is prepared.',error:'! The preview could not load. Your current input is preserved. Try again.',permission:'🔒 You do not have permission to edit this preview. Request access from its owner.',offline:'↯ You are offline in this simulation. Keep your draft and retry when connected.',long:'Long content: A representative interface must remain readable when the project title expands across multiple lines, when labels are translated into another language, and when a user increases the text size. Ordinary words should stay intact; the layout should reflow around the content rather than truncate the main task.'};
function showState(value){$('#state-select').value=value;$('#state-preview').textContent=messages[value];$('#state-preview').setAttribute('aria-busy',String(value==='loading'));$('#recover-button').hidden=value==='ready';$('#recover-button').textContent=value==='empty'?'Create a sample item':value==='permission'?'Preview access request':value==='long'?'Return to ready':'Retry preview';}
$('#state-select').addEventListener('change',e=>showState(e.target.value));$('#recover-button').addEventListener('click',()=>{showState('ready');toast('✓ Returned to the ready state.');});
function selectionStatus(){const n=selected.size;$('#selection-status').textContent=n+' item'+(n===1?'':'s')+' selected';$('#bulk-button').disabled=n===0;}
function renderRows(){const q=$('#search').value.trim().toLocaleLowerCase(),filter=$('#filter').value;let rows=labRows.filter(r=>r.name.toLocaleLowerCase().includes(q)&&(filter==='all'||r.status===filter));if(sortAscending!==null)rows.sort((a,b)=>a.name.localeCompare(b.name)*(sortAscending?1:-1));const body=$('#work-body');body.replaceChildren();rows.forEach(r=>{const tr=document.createElement('tr');const checkCell=document.createElement('td');const check=document.createElement('input');check.type='checkbox';check.checked=selected.has(r.id);check.setAttribute('aria-label','Select '+r.name);check.addEventListener('change',()=>{check.checked?selected.add(r.id):selected.delete(r.id);selectionStatus();});checkCell.append(check);tr.append(checkCell);[r.name,(r.status==='Ready'?'✓ ':'○ ')+r.status,String(r.tasks)].forEach(text=>{const td=document.createElement('td');td.textContent=text;tr.append(td);});body.append(tr);});$('#empty-list').hidden=rows.length!==0;$('#filter-status').textContent=rows.length+' results'+(filter!=='all'?' · Filter: '+filter:'')+(q?' · Query: '+$('#search').value:'');selectionStatus();}
$('#search').addEventListener('input',renderRows);$('#filter').addEventListener('change',renderRows);$('#clear-filter').addEventListener('click',()=>{$('#search').value='';$('#filter').value='all';renderRows();});$('#sort-button').addEventListener('click',()=>{sortAscending=sortAscending===null?true:!sortAscending;$('#name-heading').setAttribute('aria-sort',sortAscending?'ascending':'descending');$('#sort-button').textContent='Title '+(sortAscending?'↑':'↓');renderRows();});$('#bulk-button').addEventListener('click',()=>toast('✓ Reviewing '+selected.size+' selected demo item(s).'));
const dialog=$('#confirm-dialog');$('#delete-button').addEventListener('click',()=>dialog.showModal());$('#cancel-delete').addEventListener('click',()=>dialog.close());$('#confirm-delete').addEventListener('click',()=>{selected.clear();renderRows();dialog.close();toast('✓ Preview selection cleared.');});
if($('#scene-value'))$('#scene-value').addEventListener('input',e=>{$('#scene-output').value=e.target.value;});
const initial=new URLSearchParams(location.search).get('palette');if(initial==='A'||initial==='B')$('#palette-select').value=initial;palette($('#palette-select').value);renderRows();
'''


def example(profile, palette):
    r = RECIPES[profile['id']]
    c = r['content']
    e = html.escape
    core = core_content(profile, r)
    lab = LAB
    if profile['id'] == 6:
        # Enterprise prioritizes the working table over a marketing hero.
        start = lab.index('<div class="panel section" id="work-list">')
        end = lab.index('</section>', start)
        table = lab[start:end]
        lab = lab[:start] + lab[end:]
        core = f'<section class="hero" aria-label="Operations workspace"><div class="hero-copy"><p class="eyebrow">{e(c["brand"])} / operations</p><h1>{e(c["title"])}</h1><p>{e(c["subtitle"])}</p><button class="primary" data-action="preview">{e(c["action"])}</button></div></section>'
        core += '<div class="steps" aria-label="Illustrative operations metrics"><span><b>48</b><br>Open orders</span><span><b>3</b><br>! Critical</span><span><b>8</b><br>Crews online</span><span><b>98%</b><br>SLA target</span></div>' + table
    swatches = ''.join(f'<div class="swatch" data-swatch="{k}"><i aria-hidden="true"></i><b>{k.title()}</b><br><code></code></div>' for k in ['background','surface','text','primary','accent'])
    script = JS.replace('__PALETTES__', json.dumps(profile['palettes'])).replace(
        '__STYLE_NAME__', json.dumps(profile['name'])).replace('__ITEMS__', json.dumps(c['items']))
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(profile['name'])} — UI Design Handbook example</title><meta name="description" content="Runnable interpretation of handbook style {profile['id']:02}; exact palettes and authored component examples."><style>{css_tokens(profile,palette)}\n{CSS}</style></head>
<body data-style="{profile['id']}" data-layout="{r['layout']}" data-density="{r['density']}" data-depth="{r['depth']}"><a class="skip" href="#main">Skip to main content</a><div class="page"><header class="masthead"><a class="brand" href="#main">{e(c['brand'])}</a><div class="header-actions"><label for="palette-select">Palette<select id="palette-select"><option value="A" {'selected' if palette=='A' else ''}>A</option><option value="B" {'selected' if palette=='B' else ''}>B</option></select></label><a class="small" href="#components">Try components ↓</a></div></header><div class="shell"><nav class="nav" aria-label="Primary"><a href="#main" aria-current="page">Overview</a><a href="#work-list">Work list</a><a href="#components">Components</a><a href="#source">Design source</a></nav><main class="main" id="main">{core}{lab}<footer id="source" class="source-note"><p class="eyebrow">{profile['id']:02} / {e(profile['name'])}</p><h2 class="small" id="palette-name"></h2><div class="swatches">{swatches}</div><p><strong id="contrast-value"></strong>. Check actual component pairs and variable backgrounds separately.</p><p>Source: September 2026 English handbook, profile PDF page {profile['source_pdf_page']}; original visual reference PDF page {profile['source_example_pdf_page']}. This HTML is an authored interpretation. Content and data are illustrative. Fonts use offline system fallbacks; full source font suggestions remain in the profile.</p><p>Implementation: {e(r['layout'])} composition; {e(r['density'])} density; {r['base']} px base; {r['gap']} px gaps; {r['section']} px section rhythm; {r['radius']} px radius; {r['border']} px borders; {e(r['depth'])} depth; {r['motion_ms']} ms feedback; {e(r['imagery'])}; {e(r['interaction_grammar'])}.</p><p>Profile risk: {e(profile['watch_for'])}</p><details><summary>Exact palette CSS and authored on-action colors</summary><pre id="token-output"></pre></details></footer></main></div></div><script>{script}</script></body></html>'''


def build_gallery():
    entries=[]
    for p in CATALOG['styles']:
        roles=p['palettes']['A']['roles']
        swatches=''.join(f'<span style="background:{c}" title="{html.escape(k)} {c}"></span>' for k,c in roles.items())
        entries.append(f'''<article data-name="{html.escape(p['name'].lower())}" data-number="{p['id']}"><div class="preview"><img src="../../{p['reference_image']}" alt="Original handbook visual reference for {html.escape(p['name'])}" loading="lazy"></div><div class="card-body"><p class="eyebrow">{p['id']:02} / {html.escape(RECIPES[p['id']]['density'])} density</p><h2>{html.escape(p['name'])}</h2><p>{html.escape(p['tagline'])}</p><div class="swatches">{swatches}</div><div class="links"><a href="{Path(p['example_path']).name}?palette=A">Open A ↗</a><a href="{Path(p['example_path']).name}?palette=B">Open B ↗</a><a href="../../{p['profile_path']}">Source profile</a></div></div></article>''')
    gallery='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>32 visual languages — UI Design Handbook</title><style>*{box-sizing:border-box}body{margin:0;background:#F5F0E8;color:#22201E;font-family:Arial,sans-serif;line-height:1.5}main{max-width:1440px;margin:auto;padding:48px clamp(20px,5vw,80px)}header{border-top:8px solid #4E6A59;border-bottom:1px solid #91604A;padding:32px 0 40px}h1{font:clamp(2.7rem,7vw,6rem)/1 Georgia,serif;margin:20px 0;max-width:16ch}h2{font:1.5rem/1.15 Georgia,serif;margin:10px 0}.eyebrow{text-transform:uppercase;letter-spacing:.14em;font-size:.7rem;font-weight:bold}p{max-width:70ch}.tools{display:flex;gap:16px;align-items:center;margin:32px 0;flex-wrap:wrap}label{display:grid;gap:8px}input{font:inherit;padding:12px;min-height:44px;border:1px solid #22201E;background:#FFFCF7;color:#22201E;min-width:min(320px,80vw)}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}article{background:#FFFCF7;border:1px solid #C9BBA7;min-width:0}.preview{height:260px;background:#EEE7DC;overflow:hidden;text-align:center}.preview img{height:100%;max-width:100%;object-fit:contain}.card-body{padding:24px}.card-body p{font-size:.9rem}.swatches{display:flex;border:1px solid #22201E;margin:20px 0}.swatches span{height:24px;flex:1}.links{display:flex;gap:16px;flex-wrap:wrap}a{color:#344E3E;text-underline-offset:4px;min-height:44px;display:inline-flex;align-items:center;font-size:.85rem;font-weight:bold}a:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid #22201E;outline-offset:4px}footer{border-top:1px solid #91604A;margin-top:48px;padding-top:24px;font-size:.85rem}details{margin:24px 0}summary{cursor:pointer;min-height:44px}#count{font-size:.9rem}[hidden]{display:none!important}@media(max-width:1000px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:600px){main{padding-top:24px}.grid{grid-template-columns:1fr}.preview{height:330px}}</style></head><body><main><header><p class="eyebrow">September 2026 / English handbook / applied edition</p><h1>32 ways to give an interface a voice.</h1><p>All handbook profiles, exact palettes and original visual references. Open a runnable example in palette A or B, inspect the source, and try responsive components and difficult states.</p><details><summary>How to use this gallery</summary><p>Original images are references from the supplied handbook. The linked HTML examples are authored interpretations with offline illustrations and system font fallbacks. Their component laboratory demonstrates states; remove it when adapting a real product. Palette B changes mood and is only a dark theme when the source explicitly says so.</p></details></header><div class="tools"><label for="search">Find a visual language<input id="search" type="search" placeholder="Search name or number"></label><span id="count" role="status">32 styles</span></div><section class="grid" aria-label="The 32 visual languages">__CARDS__</section><p id="empty" hidden>No matching style. Try a different name or number.</p><footer><p>The five swatches always mean BG · Surface · Text · Primary · Accent. The source Text/BG ratio does not certify all component colors or the complete interface.</p><a href="../../references/full-handbook.md">Complete supplied handbook →</a></footer></main><script>const cards=[...document.querySelectorAll('article')];document.querySelector('#search').addEventListener('input',e=>{const q=e.target.value.toLowerCase().trim();let n=0;cards.forEach(c=>{const visible=c.dataset.name.includes(q)||c.dataset.number===q||c.dataset.number.padStart(2,'0')===q;c.hidden=!visible;if(visible)n++;});document.querySelector('#count').textContent=n+' style'+(n===1?'':'s');document.querySelector('#empty').hidden=n!==0;});</script></body></html>'''.replace('__CARDS__','\n'.join(entries))
    (BASE/'assets/examples/index.html').write_text(gallery,encoding='utf-8')


def verify():
    styles=CATALOG['styles']
    assert len(styles)==32 and {p['id'] for p in styles}==set(range(1,33))
    palettes=0
    for p in styles:
        assert p['id'] in RECIPES
        for path in [p['profile_path'],p['example_path'],p['reference_image']]:
            assert (BASE/path).is_file(), f'Missing file: {path}'
        for letter in ['A','B']:
            pal=p['palettes'][letter]
            assert list(pal['roles'])==CATALOG['palette_role_order']
            ratio=contrast(pal['roles']['text'],pal['roles']['background'])
            assert abs(ratio-pal['text_on_background_printed'])<.065
            assert contrast(on_color(pal['roles']['primary']),pal['roles']['primary'])>=4.5
            assert contrast(on_color(pal['roles']['accent']),pal['roles']['accent'])>=4.5
            palettes+=1
    source=json.loads((BASE/'references/source-pages.json').read_text(encoding='utf-8'))
    assert len(source['pages'])==94
    assert len(list((BASE/'assets/source-pages').glob('page-*.webp')))==94
    return {'styles':32,'palettes':palettes,'source_pages':94,
            'examples':32,'palette_text_ratios':'matched source rounding',
            'on_action_pairs':'all 128 authored pairs >= 4.5:1',
            'scope':'data and resource integrity; not a full accessibility or native platform audit'}


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest='command',required=True)
    commands.add_parser('list')
    for command in ['profile','tokens','example']:
        sub=commands.add_parser(command)
        sub.add_argument('--style',required=True,help='Number 01–32 or unique name')
        if command!='profile':sub.add_argument('--palette',choices=['A','B'],default='A')
        if command=='tokens':sub.add_argument('--format',choices=['css','json'],default='css')
        if command=='example':sub.add_argument('--out',type=Path,required=True)
    sub=commands.add_parser('contrast')
    sub.add_argument('--foreground',required=True)
    sub.add_argument('--background',required=True)
    commands.add_parser('verify')
    args=parser.parse_args(argv)
    try:
        if args.command=='list':
            print('\n'.join(f"{p['id']:02}  {p['name']}" for p in CATALOG['styles']))
        elif args.command=='profile':
            p=resolve(args.style)
            print((BASE/p['profile_path']).read_text(encoding='utf-8'))
        elif args.command=='tokens':
            p=resolve(args.style)
            print(css_tokens(p,args.palette) if args.format=='css' else
                  json.dumps(tokens(p,args.palette),ensure_ascii=False,indent=2))
        elif args.command=='example':
            p=resolve(args.style)
            if args.out.exists():
                raise ValueError(f'Output already exists: {args.out}. Choose a new path to preserve existing work.')
            args.out.parent.mkdir(parents=True,exist_ok=True)
            args.out.write_text(example(p,args.palette),encoding='utf-8')
            print(args.out.resolve())
        elif args.command=='contrast':
            ratio=contrast(args.foreground,args.background)
            print(json.dumps({'ratio':round(ratio,3),'normal_text_AA':ratio>=4.5,
                              'large_text_AA':ratio>=3,'normal_text_AAA':ratio>=7,
                              'scope':'This opaque color pair only; not overall interface compliance.'},indent=2))
        else:print(json.dumps(verify(),indent=2))
    except (ValueError,AssertionError) as error:
        parser.exit(2,f'Error: {error}\n')


if __name__=='__main__':
    main()
