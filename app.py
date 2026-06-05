from flask import Flask, render_template_string

app = Flask(__name__)

COMMANDS = [
    ("!ping",            "Bot gecikmesini gösterir.",          "Genel"),
    ("!yardim",          "Tüm komutları listeler.",            "Genel"),
    ("!sunucu",          "Sunucu bilgilerini gösterir.",       "Genel"),
    ("!kullanici [@kişi]", "Kullanıcı bilgilerini gösterir.",   "Genel"),
    ("!zar [yüz]",       "Zar atar. Varsayılan: 6.",           "Genel"),
    ("!kick @kişi",      "Üyeyi sunucudan atar.",              "Moderasyon"),
    ("!ban @kişi",       "Üyeyi yasaklar.",                    "Moderasyon"),
    ("!temizle [sayı]",  "Belirtilen sayıda mesajı siler.",    "Moderasyon"),
]

HTML = """<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Nexus Bot</title>
  <link
    href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Outfit:wght@400;600;800&display=swap"
    rel="stylesheet">
  <style>
    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      min-height: 100vh;
      background: #060610;
      color: #dde1f0;
      font-family: 'Outfit', sans-serif;
      overflow-x: hidden;
    }

    /* ── Starfield canvas ── */
    #stars {
      position: fixed;
      inset: 0;
      z-index: 0;
    }

    /* ── Accent blobs ── */
    .blob {
      position: fixed;
      border-radius: 50%;
      filter: blur(100px);
      opacity: .18;
      pointer-events: none;
      z-index: 0;
    }
    .b1 {
      width: 520px;
      height: 520px;
      background: #5865f2;
      top: -160px;
      left: -160px;
    }
    .b2 {
      width: 380px;
      height: 380px;
      background: #eb459e;
      bottom: -100px;
      right: -100px;
    }

    /* ── Layout ── */
    .wrap {
      position: relative;
      z-index: 1;
      max-width: 780px;
      margin: 0 auto;
      padding: 0 24px 80px;
    }

    /* ── Header ── */
    header {
      padding: 64px 0 52px;
      animation: up .7s ease both;
    }
    .logo-row {
      display: flex;
      align-items: center;
      gap: 16px;
      margin-bottom: 12px;
    }
    .logo {
      width: 52px;
      height: 52px;
      border-radius: 14px;
      background: linear-gradient(135deg,#5865f2,#eb459e);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 24px;
      flex-shrink: 0;
    }
    h1 {
      font-size: 2rem;
      font-weight: 800;
      letter-spacing: -.03em;
    }
    h1 em {
      font-style: normal;
      color: #5865f2;
    }
    .pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(87,242,135,.1);
      border: 1px solid rgba(87,242,135,.22);
      color: #57f287;
      font-family: 'Space Mono', monospace;
      font-size: .68rem;
      padding: 3px 10px;
      border-radius: 99px;
    }
    .dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: #57f287;
      animation: blink 2s ease infinite;
    }

    /* ── Filter tabs ── */
    .tabs {
      display: flex;
      gap: 8px;
      margin-bottom: 24px;
      animation: up .6s .1s ease both;
    }
    .tab {
      background: rgba(255,255,255,.04);
      border: 1px solid rgba(255,255,255,.08);
      color: #888;
      font-family: 'Space Mono', monospace;
      font-size: .7rem;
      padding: 6px 14px;
      border-radius: 8px;
      cursor: pointer;
      transition: all .2s;
    }
    .tab:hover,
    .tab.on {
      border-color: #5865f2;
      color: #dde1f0;
      background: rgba(88,101,242,.12);
    }

    /* ── Table ── */
    .tbl-wrap {
      animation: up .6s .15s ease both;
      overflow: hidden;
      border-radius: 14px;
      border: 1px solid rgba(255,255,255,.07);
    }
    table {
      width: 100%;
      border-collapse: collapse;
    }
    thead tr {
      background: rgba(88,101,242,.08);
    }
    th {
      font-family: 'Space Mono', monospace;
      font-size: .65rem;
      text-transform: uppercase;
      letter-spacing: .1em;
      color: #5865f2;
      padding: 12px 18px;
      text-align: left;
    }
    tbody tr {
      border-top: 1px solid rgba(255,255,255,.05);
      transition: background .15s;
    }
    tbody tr:hover {
      background: rgba(255,255,255,.03);
    }
    td {
      padding: 13px 18px;
      font-size: .88rem;
      vertical-align: middle;
    }
    .cmd {
      font-family: 'Space Mono', monospace;
      color: #a5b4fc;
      font-size: .82rem;
    }
    .badge {
      font-family: 'Space Mono', monospace;
      font-size: .65rem;
      padding: 3px 9px;
      border-radius: 6px;
      white-space: nowrap;
    }
    .g {
      background: rgba(88,101,242,.15);
      color: #818cf8;
      border: 1px solid rgba(88,101,242,.25);
    }
    .m {
      background: rgba(235,69,158,.12);
      color: #f472b6;
      border: 1px solid rgba(235,69,158,.25);
    }

    /* ── Animations ── */
    @keyframes up {
      from {
        opacity: 0;
        transform: translateY(14px);
      }
      to {
        opacity: 1;
        transform: none;
      }
    }
    @keyframes blink {
      0%,
      100% {
        opacity: 1;
      }
      50% {
        opacity: .3;
      }
    }
  </style>
</head>
<body>

<canvas id="stars"></canvas>
<div class="blob b1"></div>
<div class="blob b2"></div>

<div class="wrap">
  <header>
    <div class="logo-row">
      <div class="logo">⚡</div>
      <h1>Nexus <em>Bot</em></h1>
    </div>
    <div class="pill"><span class="dot"></span> Aktif &amp; Çalışıyor</div>
  </header>

  <div class="tabs" id="tabs">
    <button class="tab on" data-cat="Tümü">Tümü</button>
    <button class="tab" data-cat="Genel">Genel</button>
    <button class="tab" data-cat="Moderasyon">Moderasyon</button>
  </div>

  <div class="tbl-wrap">
    <table>
      <thead>
        <tr>
          <th>Komut</th>
          <th>Açıklama</th>
          <th>Kategori</th>
        </tr>
      </thead>
      <tbody id="tbody">
        {% for cmd, desc, cat in commands %}
        <tr data-cat="{{ cat }}">
          <td class="cmd">{{ cmd }}</td>
          <td>{{ desc }}</td>
          <td>
            <span class="badge {{ 'g' if cat == 'Genel' else 'm' }}">
              {{ cat }}
            </span>
          </td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
</div>

<script>
  /* Stars */
  const c = document.getElementById('stars');
  const ctx = c.getContext('2d');
  let W;
  let H;
  let stars = [];

  function resize() {
    W = c.width = innerWidth;
    H = c.height = innerHeight;
  }

  function init() {
    stars = Array.from(
      { length: 140 },
      () => ({
        x: Math.random() * W,
        y: Math.random() * H,
        r: Math.random() * 1.2 + .2,
        a: Math.random(),
        s: Math.random() * .4 + .2,
      }),
    );
  }

  function draw() {
    ctx.clearRect(0, 0, W, H);

    stars.forEach(s => {
      s.a += s.s * .008;
      if (s.a > 1) {
        s.a = 0;
      }

      ctx.globalAlpha = Math.abs(Math.sin(s.a));
      ctx.fillStyle = '#fff';
      ctx.beginPath();
      ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
      ctx.fill();
    });

    ctx.globalAlpha = 1;
    requestAnimationFrame(draw);
  }

  resize();
  init();
  draw();

  window.addEventListener('resize', () => {
    resize();
    init();
  });

  /* Filter tabs */
  document.getElementById('tabs').addEventListener('click', e => {
    const btn = e.target.closest('.tab');
    if (!btn) {
      return;
    }

    document.querySelectorAll('.tab').forEach(t => {
      t.classList.remove('on');
    });

    btn.classList.add('on');

    const cat = btn.dataset.cat;

    document.querySelectorAll('#tbody tr').forEach(tr => {
      tr.style.display = (cat === 'Tümü' || tr.dataset.cat === cat)
        ? ''
        : 'none';
    });
  });
</script>

</body>
</html>"""


@app.route("/")
def home():
    return render_template_string(HTML, commands=COMMANDS)


if __name__ == "__main__":
    app.run(debug=True)
