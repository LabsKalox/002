"""Vocal Riser — Reel/Meta "Seco ou com riser?". Gera film/index.html.
Locução (ElevenLabs, voz do Lucas) em 2 partes a 1,15x; riser = export real do plugin; batida 122 bpm própria (sintetizada)."""
K = 1.1; BAR = 4 * 60 / 122
DROP = 4 * BAR                      # 7,869 s: drop no compasso 5
RISER = DROP - 1.933                # riser real termina no drop
VO_B = 8.6                          # segunda parte da locução
A = lambda t: t / K; Bt = lambda t: VO_B + (t - 7.85) / K
TOTAL = round(Bt(21.63) + 0.4, 3)
f = lambda x: f"{x:.3f}"
VX, VY, VW, VH = 65, 300, 950, 750   # quadro do plugin (faixa segura 270–1250)

# legendas (≤ 6 palavras, caixa alta), cada uma só enquanto a frase correspondente toca
CAPS = [(0.0, A(2.31) + 0.1, "PLUGIN:<br>SEU VOCAL ENTRA SECO?"),
        (A(2.5), A(4.5), "VOCAL RISER<br>VST3 · AU"),
        (A(4.5), RISER + 0.85, "SUBIDA DO VOCAL<br>ATÉ O DROP"),
        (Bt(7.9), Bt(9.72), "10 PRESETS PRONTOS"),
        (Bt(9.72), Bt(13.05), "SUBIDA DE 1 A 4<br>COMPASSOS"),
        (Bt(13.05), Bt(15.1), "VOCAL RISER BY KALOX"),
        (Bt(15.1), Bt(17.5), "+20 PRODUTORES<br>JÁ COMPRARAM"),
        (Bt(17.5), Bt(18.93), "R$ 15,90 NO PIX"),
        (Bt(18.93), Bt(20.36), "MAC E WINDOWS<br>VST3 · AU"),
        (Bt(20.36), TOTAL, "TOCA EM SAIBA MAIS")]

# tomadas: (id, início, fim, tipo, fonte, media_start)
SHOTS = [("s1", 0.0, 0.95, "ui", "main", 0), ("s2", 0.95, 2.0, "vid", "v2", 0.0),
         ("s3", 2.0, 3.4, "ui", "select", 0), ("s4", 3.4, 4.6, "vid", "v1", 0.2),
         ("s5", 4.6, RISER, "ui", "main", 0), ("s6", RISER, DROP, "ui", "main", 0),
         ("s7", DROP, 9.3, "vid", "v3", 2.15), ("s8", 9.3, 10.3, "ui", "select", 0),
         ("s9", 10.3, 11.6, "ui", "main", 0), ("s10", 11.6, 13.0, "ui", "source", 0),
         ("s11", 13.0, 14.9, "vid", "v2", 3.6), ("s12", 14.9, 16.9, "vid", "v3", 3.4),
         ("s13", 16.9, TOTAL, "ui", "main", 0)]
IMG = {"main": ("plugin-main.png", 1240, 1260), "select": ("plugin-select.png", 1912, 2000), "source": ("plugin-source.png", 1968, 2000)}

def overlays(kind):
    if kind == "main":   # barras do riser (tinta que sai da esquerda p/ direita), anel do knob, "4 BARS", seta do preset
        return ('<div class="tint" style="left:312px;top:205px;width:620px;height:175px"></div>'
                '<div class="ring" style="left:340px;top:435px;width:560px;height:560px"></div>'
                '<div class="box bars4" style="left:640px;top:978px;width:140px;height:46px"></div>'
                '<div class="box arrow" style="left:722px;top:14px;width:72px;height:60px"></div>')
    if kind == "select":
        return ('<div class="playhead" style="left:860px;top:350px;height:285px"></div>'
                '<div class="box arrow" style="left:1100px;top:78px;width:120px;height:88px"></div>'
                '<div class="box preset" style="left:528px;top:72px;width:462px;height:98px"></div>')
    return ('<div class="ringsm" style="left:1238px;top:1238px;width:190px;height:190px"></div>'
            '<div class="ringsm b2" style="left:1590px;top:1238px;width:190px;height:190px"></div>'
            '<div class="box host" style="left:925px;top:1035px;width:350px;height:80px"></div>')

def cam(sid, t, cx, cy, s, dur=0, ease="power1.inOut"):
    x, y = VW / 2 - cx * s, VH / 2 - cy * s
    if dur == 0: return f'tl.set("#{sid} .stage", {{ x: {x:.1f}, y: {y:.1f}, scale: {s} }}, {f(t)});'
    return f'tl.to("#{sid} .stage", {{ x: {x:.1f}, y: {y:.1f}, scale: {s}, duration: {f(dur)}, ease: "{ease}" }}, {f(t)});'

html_shots, js = [], []
for sid, a, b, kind, src, ms in SHOTS:
    if kind == "vid":
        html_shots.append(f'      <video id="{sid}" class="clip full" src="assets/raw/{src}.mp4" data-start="{f(a)}" data-duration="{f(b - a)}" data-media-start="{f(ms)}" data-track-index="0" muted playsinline></video>')
        js.append(f'tl.fromTo("#{sid}", {{ scale: 1.0 }}, {{ scale: 1.06, duration: {f(b - a)}, ease: "none", immediateRender: false }}, {f(a)});')
    else:
        fn, w, h = IMG[src]
        html_shots.append(f'''      <div id="{sid}" class="clip uiscene" data-start="{f(a)}" data-duration="{f(b - a)}" data-track-index="0">
        <div class="view"><div class="stage" style="width:{w}px;height:{h}px"><img src="assets/ui/{fn}" alt="Interface do Vocal Riser" style="width:{w}px;height:{h}px" />{overlays(src)}</div></div>
      </div>''')

# câmeras e animações de cada tomada com interface
d = lambda a, b: b - a
js += [cam("s1", 0.0, 620, 560, 0.62), cam("s1", 0.0, 620, 330, 1.05, 0.95, "power2.out"),
       f'tl.set("#s1 .tint", {{ opacity: 1, x: 0 }}, 0);',
       cam("s3", 2.0, 880, 125, 0.95), cam("s3", 2.75, 958, 500, 0.62, 0.6),
       f'tl.fromTo("#s3 .arrow", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08, immediateRender: false }}, 2.45).to("#s3 .arrow", {{ opacity: 0, duration: 0.25 }}, 2.7);',
       f'tl.fromTo("#s3 .preset", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15, immediateRender: false }}, 2.5).to("#s3 .preset", {{ opacity: 0, duration: 0.3 }}, 2.95);',
       f'tl.fromTo("#s3 .playhead", {{ x: 0, opacity: 0 }}, {{ x: 730, opacity: 1, duration: 0.95, ease: "none", immediateRender: false }}, 2.45);',
       cam("s5", 4.6, 620, 700, 0.95), cam("s5", 4.6, 620, 760, 1.12, d(4.6, RISER), "none"),
       f'tl.fromTo("#s5 .ring", {{ opacity: 0.2, scale: 0.97 }}, {{ opacity: 1, scale: 1.02, duration: 0.35, repeat: 3, yoyo: true, ease: "sine.inOut", immediateRender: false }}, 4.6);',
       f'tl.fromTo("#s5 .bars4", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15, immediateRender: false }}, 4.95);',
       f'tl.set("#s5 .tint", {{ opacity: 0 }}, 4.6);',
       # riser real tocando: as barras acendem da esquerda p/ direita no tempo do som
       cam("s6", RISER, 600, 300, 1.2), cam("s6", RISER, 640, 295, 1.42, d(RISER, DROP), "power1.in"),
       f'tl.fromTo("#s6 .tint", {{ opacity: 1, x: 0, scaleX: 1 }}, {{ x: 620, scaleX: 0, duration: {f(d(RISER, DROP))}, ease: "power1.in", immediateRender: false }}, {f(RISER)});',
       cam("s8", 9.3, 880, 125, 0.95), cam("s8", 9.3, 900, 140, 1.02, 1.0, "none"),
       f'tl.fromTo("#s8 .arrow", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08, immediateRender: false }}, 9.45).to("#s8 .arrow", {{ opacity: 0, duration: 0.2 }}, 9.62);',
       f'tl.fromTo("#s8 .arrow", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08, immediateRender: false }}, 9.85).to("#s8 .arrow", {{ opacity: 0, duration: 0.2 }}, 10.02);',
       f'tl.set("#s8 .playhead", {{ opacity: 0 }}, 9.3);',
       cam("s9", 10.3, 620, 880, 1.15), cam("s9", 10.3, 620, 860, 0.95, d(10.3, 11.6), "power1.out"),
       f'tl.set("#s9 .tint", {{ opacity: 0 }}, 10.3);',
       f'tl.fromTo("#s9 .bars4", {{ opacity: 0.2 }}, {{ opacity: 1, duration: 0.3, repeat: 3, yoyo: true, immediateRender: false }}, 10.35);',
       f'tl.fromTo("#s9 .ring", {{ opacity: 0.3 }}, {{ opacity: 1, duration: 0.4, repeat: 2, yoyo: true, immediateRender: false }}, 10.35);',
       cam("s10", 11.6, 1150, 1180, 0.62), cam("s10", 11.6, 1250, 1260, 0.72, d(11.6, 13.0), "none"),
       f'tl.fromTo("#s10 .ringsm", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, stagger: 0.25, immediateRender: false }}, 11.8);',
       f'tl.fromTo("#s10 .host", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, immediateRender: false }}, 11.65);',
       cam("s13", 16.9, 620, 630, 0.59), cam("s13", 16.9, 620, 600, 0.66, d(16.9, TOTAL), "none"),
       f'tl.set("#s13 .tint", {{ opacity: 0 }}, 16.9);',
       f'tl.fromTo("#s13 .ring", {{ opacity: 0.25 }}, {{ opacity: 0.9, duration: 0.6, repeat: 5, yoyo: true, ease: "sine.inOut", immediateRender: false }}, 16.9);']

cap_html = "\n".join(f'      <div id="c{i}" class="clip cap" data-start="{f(a)}" data-duration="{f(b - a)}" data-track-index="7"><span class="in">{t}</span></div>' for i, (a, b, t) in enumerate(CAPS))
js += [f'tl.fromTo("#c{i} .in", {{ scale: 0.6, opacity: 0, y: 20 }}, {{ scale: 1, opacity: 1, y: 0, duration: 0.16, ease: "back.out(2.2)", immediateRender: false }}, {f(a)});' for i, (a, b, t) in enumerate(CAPS)]

audio = [("vo-a", "voice/vo-a.wav", 0.0, 7.136063, 0, 1.0), ("vo-b", "voice/vo-b.wav", VO_B, 12.523792, 0, 1.0),
         ("hit0", "sfx/hit.wav", 0.0, 0.7, 0, 0.45), ("beat-seco", "audio/beat.wav", 0.0, BAR, 0, 0.42),
         ("beat-build", "audio/beat-muffled.wav", BAR, DROP - BAR, BAR, 0.16), ("riser", "audio/riser.mp3", RISER, 1.933, 0, 0.95),
         ("hit1", "sfx/hit.wav", DROP, 0.7, 0, 0.55), ("beat-drop", "audio/beat.wav", DROP, VO_B - DROP, DROP, 0.5),
         ("beat-bed", "audio/beat.wav", VO_B, TOTAL - VO_B, VO_B, 0.10),
         ("clk1", "sfx/click.wav", 2.45, 0.07, 0, 0.25), ("clk2", "sfx/click.wav", 9.45, 0.07, 0, 0.2), ("clk3", "sfx/click.wav", 9.85, 0.07, 0, 0.2)]
aud_html = "\n".join(f'      <audio id="{i}" class="clip" src="assets/{s}" data-start="{f(a)}" data-duration="{f(du)}" data-media-start="{f(ms)}" data-track-index="{1 + n % 4}" data-volume="{v}"{" data-fade-out=\"0.6\"" if i == "beat-bed" else ""}></audio>' for n, (i, s, a, du, ms, v) in enumerate(audio))

html = f'''<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Mont"; src: url("assets/fonts/montserrat-latin-wght-normal.woff2") format("woff2"); font-weight: 100 900; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #000; font-family: "Mont", sans-serif; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; transform-origin: 50% 40%; }}
      .uiscene {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: radial-gradient(ellipse at 50% 35%, #0f2a0f 0, #050805 55%, #000 100%); }}
      .view {{ position: absolute; left: {VX}px; top: {VY}px; width: {VW}px; height: {VH}px; overflow: hidden; border-radius: 26px; background: #080b08;
               box-shadow: 0 0 0 3px rgba(80,240,40,.55), 0 0 60px rgba(80,240,40,.28), 0 30px 80px rgba(0,0,0,.8); }}
      .stage {{ position: absolute; left: 0; top: 0; transform-origin: 0 0; }}
      .stage img {{ position: absolute; left: 0; top: 0; display: block; }}
      .tint {{ position: absolute; background: rgba(6,10,6,.82); transform-origin: 100% 50%; }}
      .ring {{ position: absolute; border-radius: 50%; box-shadow: 0 0 60px 10px rgba(80,240,40,.45), inset 0 0 50px rgba(80,240,40,.35); opacity: 0; transform-origin: 50% 50%; }}
      .ringsm {{ position: absolute; border-radius: 50%; border: 5px solid #5cf52a; box-shadow: 0 0 30px rgba(80,240,40,.7); opacity: 0; }}
      .box {{ position: absolute; border: 4px solid #5cf52a; border-radius: 14px; box-shadow: 0 0 26px rgba(80,240,40,.7); opacity: 0; }}
      .playhead {{ position: absolute; width: 5px; background: #eaffde; box-shadow: 0 0 18px #5cf52a, 0 0 36px rgba(80,240,40,.8); opacity: 0; }}
      .cap {{ position: absolute; left: 65px; right: 65px; top: 1085px; text-align: center; z-index: 30; }}
      .cap .in {{ display: inline-block; color: #fff; font-weight: 900; font-size: 64px; line-height: 1.08; paint-order: stroke fill; -webkit-text-stroke: 14px #000; text-shadow: 0 8px 20px rgba(0,0,0,.75); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(html_shots)}
{aud_html}
{cap_html}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {(chr(10) + "      ").join(js)}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open("film/index.html", "w", encoding="utf-8").write(html)
print("total", TOTAL, "riser", round(RISER, 3), "drop", round(DROP, 3))
