"""Design system (CSS) and reusable card components."""
import html
import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=DM+Sans:wght@400;500;700&display=swap');
:root{--ink:#141a2e;--ink2:#4a5068;--cream:#faf6ee;--card:#ffffff;--line:#e8e1d2;--amber:#f2a516;--teal:#0e7c72;--plum:#5b3a8c}
html,body,[class*="css"],.stApp{font-family:'DM Sans',sans-serif;color:var(--ink)}
.stApp{background:var(--cream)}
header[data-testid="stHeader"]{background:rgba(250,246,238,.9);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.block-container{max-width:1180px;padding-top:2.2rem}
h1,h2,h3{font-family:'Instrument Serif',serif!important;font-weight:400!important;letter-spacing:-.01em}
.hero{background:linear-gradient(135deg,#141a2e 0%,#2b2160 60%,#5b3a8c 100%);color:#fff;border-radius:24px;padding:3.2rem 2.6rem;margin-bottom:1.6rem;position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;right:-60px;top:-60px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,rgba(242,165,22,.55),transparent 70%)}
.hero h1{color:#fff;font-size:3.1rem;line-height:1.05;margin:0 0 .6rem}.hero h1 em{color:var(--amber)}
.hero p{color:#d9d6ee;max-width:560px;font-size:1.05rem;margin:0}
.kicker{text-transform:uppercase;letter-spacing:.14em;font-size:.72rem;font-weight:700;color:var(--teal)}
.hero .kicker{color:var(--amber)}
.tcard{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:1.1rem 1.15rem;height:100%;transition:transform .18s,box-shadow .18s,border-color .18s}
.tcard:hover{transform:translateY(-4px);box-shadow:0 14px 30px rgba(20,26,46,.12);border-color:var(--amber)}
.tcard h4{font-family:'Instrument Serif',serif;font-size:1.28rem;line-height:1.2;margin:.15rem 0 .25rem;font-weight:400}
.tcard h4 a{color:var(--ink);text-decoration:none}.tcard h4 a:hover{color:var(--plum)}
.meta{color:var(--ink2);font-size:.82rem}.desc{color:var(--ink2);font-size:.88rem;margin:.55rem 0}
.chip{display:inline-block;background:#f1ebff;color:var(--plum);border-radius:999px;padding:.12rem .6rem;font-size:.72rem;margin:0 .25rem .25rem 0;font-weight:500}
.score{float:right;background:var(--teal);color:#fff;border-radius:999px;padding:.1rem .6rem;font-size:.75rem;font-weight:700}
.why{border-left:3px solid var(--amber);padding-left:.6rem;font-size:.8rem;color:var(--ink2);margin-top:.5rem}
.stat{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:1rem 1.2rem}
.stat b{font-family:'Instrument Serif',serif;font-size:2rem;font-weight:400;display:block}.stat span{color:var(--ink2);font-size:.82rem}
.stButton>button,.stLinkButton>a{border-radius:999px;border:1px solid var(--ink);font-weight:500}
.stButton>button[kind="primary"]{background:var(--ink);color:#fff}.stButton>button:hover{border-color:var(--amber);color:var(--amber)}
.foot{text-align:center;color:var(--ink2);font-size:.82rem;margin-top:3rem;padding-top:1rem;border-top:1px solid var(--line)}
@media(max-width:700px){.hero{padding:2rem 1.3rem}.hero h1{font-size:2.2rem}}
</style>
"""

def inject(): st.markdown(CSS, unsafe_allow_html=True)

def e(x) -> str: return html.escape(str(x))

def fmt_views(v: float) -> str:
    return f"{v/1e6:.1f}M" if v >= 1e6 else f"{v/1e3:.0f}K" if v >= 1e3 else str(int(v))

def card(r, score: float | None = None, why: str | None = None, n_desc: int = 150) -> str:
    d = r.description if len(r.description) <= n_desc else r.description[:n_desc].rsplit(" ", 1)[0] + "..."
    chips = "".join(f'<span class="chip">{e(t)}</span>' for t in r.topics[:3])
    badge = f'<span class="score">{score*100:.0f}% match</span>' if score is not None else ""
    w = f'<div class="why"><b>Why:</b> {e(why)}</div>' if why else ""
    return (f'<div class="tcard">{badge}<div class="meta">{e(r.speaker)} · {r.minutes:.0f} min · {fmt_views(r.views)} views · {int(r.published_year)}</div>'
            f'<h4><a href="{e(r.url)}" target="_blank">{e(r.title)}</a></h4><div class="desc">{e(d)}</div>{chips}{w}</div>')

def grid(df, cols=3, scores=False):
    rows = list(df.itertuples())
    for i in range(0, len(rows), cols):
        for c, r in zip(st.columns(cols), rows[i:i+cols]):
            c.markdown(card(r, getattr(r, "similarity", None) if scores else None, getattr(r, "why", None) if scores else None), unsafe_allow_html=True)
            c.write("")

def empty(msg: str): st.info(msg, icon="🔎")
