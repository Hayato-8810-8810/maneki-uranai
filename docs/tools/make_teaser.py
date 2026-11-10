# 3つの占いの宣伝＋「新しい診断を準備中」の予告投稿（1080×1350×5枚）
# 使い方：python3 docs/tools/make_teaser.py 出力先フォルダ   （Playwrightが必要）
from playwright.sync_api import sync_playwright
import base64, os, sys

out = sys.argv[1] if len(sys.argv) > 1 else "docs/assets/instagram_teaser"
os.makedirs(out, exist_ok=True)
b64 = lambda p, t: f"data:image/{t};base64," + base64.b64encode(open(p, "rb").read()).decode()
BRAND = b64("site/images/brand.webp", "webp")
OGP = {k: b64(f"site/{k}/images/ogp.png", "png") for k in ("suuhi", "aura", "tarot")}
CH = [b64(f"site/suuhi/images/chara_{n}.webp", "webp") for n in (1, 3, 8)]

CSS = '''
*{box-sizing:border-box;margin:0}
body{font-family:"Noto Sans CJK JP",sans-serif}
.serif{font-family:"Noto Serif CJK JP",serif;font-weight:700}
.cv{position:relative;overflow:hidden;width:1080px;height:1350px;color:#F4EEDD;display:flex;flex-direction:column;align-items:center;padding:100px 80px 0;
 background:radial-gradient(70% 45% at 50% 38%,#3A2A6B 0%,transparent 100%),#0E0A1F}
.stars{position:absolute;inset:0;background-image:radial-gradient(1.6px 1.6px at 12% 18%,#fff8,transparent),radial-gradient(1.4px 1.4px at 82% 12%,#fff9,transparent),radial-gradient(1.8px 1.8px at 70% 34%,#fff6,transparent),radial-gradient(1.4px 1.4px at 22% 62%,#fff7,transparent),radial-gradient(1.6px 1.6px at 90% 70%,#fff8,transparent),radial-gradient(1.2px 1.2px at 40% 86%,#fff6,transparent),radial-gradient(1.5px 1.5px at 8% 90%,#fff7,transparent),radial-gradient(1.3px 1.3px at 58% 8%,#fff8,transparent)}
.eyebrow{color:#F2C95C;font-weight:700;letter-spacing:.24em;font-size:28px}
.foot{position:absolute;left:80px;right:80px;bottom:60px;display:flex;align-items:center;justify-content:space-between;font-size:26px;color:#CFC3EE}
.foot span{display:flex;align-items:center;gap:14px}.foot img{border-radius:50%;background:#fff}
.foot b{color:#F2C95C}
.row{display:flex;gap:26px;margin-top:80px;align-items:flex-end}
.c{width:205px;height:330px;border-radius:18px;position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 40px rgba(0,0,0,.45)}
.c::after{content:"";position:absolute;inset:8px;border:1.5px solid rgba(255,255,255,.55);border-radius:12px}
.lab{margin-top:18px;font-size:24px;font-weight:700;text-align:center;line-height:1.35}
.it{display:flex;flex-direction:column;align-items:center}
.q{background:radial-gradient(circle at 50% 45%,#5B3FA0 0%,#1B1238 75%);border:2px solid #F2C95C;box-shadow:0 0 60px rgba(242,201,92,.45)}
.q::after{border-color:rgba(242,201,92,.6)}
.q b{font-family:"Noto Serif CJK JP",serif;font-size:130px;color:#F2C95C;text-shadow:0 0 30px rgba(242,201,92,.7)}
.ogp{width:920px;border-radius:22px;box-shadow:0 16px 50px rgba(0,0,0,.5);margin-top:44px}
.txt{font-size:32px;line-height:1.8;text-align:center;margin-top:40px;color:#E8E1F5}
.pill{display:inline-block;margin-top:36px;border:2px solid #F2C95C;color:#F2C95C;border-radius:999px;padding:14px 40px;font-size:28px;font-weight:700}
'''

def foot(right="プロフィールのリンクから"):
    return f'<div class="foot"><span><img src="{BRAND}" width="58" height="58">まねき占い堂</span><b>{right}</b></div>'

suuhi_card = f'<div class="c" style="background:#F6F4FA;flex-direction:column;gap:2px"><img src="{CH[2]}" width="150"><div style="display:flex"><img src="{CH[0]}" width="80"><img src="{CH[1]}" width="80"></div></div>'
aura_card = '<div class="c" style="background:radial-gradient(circle at 50% 42%,#FFA3C2 0%,#8A4FD8 30%,#1B1238 62%)"></div>'
tarot_card = f'<div class="c" style="background:#B93A24"><img src="{BRAND}" width="130" style="border-radius:50%;background:#F7F1E3;padding:6px"></div>'
q_card = '<div class="c q"><b>？</b></div>'

pages = []
# 1 表紙
pages.append(f'''<div class="cv"><div class="stars"></div>
  <p class="eyebrow">MANEKI URANAI-DO</p>
  <p class="serif" style="font-size:78px;line-height:1.4;text-align:center;margin-top:20px">招き猫の占い、<br>3つ公開中。</p>
  <p style="font-size:34px;color:#CFC3EE;margin-top:22px">そして、もうひとつ——</p>
  <div class="row">
    <div class="it">{suuhi_card}<p class="lab">仕事とお金の<br>数秘診断</p></div>
    <div class="it">{aura_card}<p class="lab">魂の色<br>診断</p></div>
    <div class="it">{tarot_card}<p class="lab">福めくり<br>タロット</p></div>
    <div class="it">{q_card}<p class="lab" style="color:#F2C95C">近日<br>公開</p></div>
  </div>
  <p class="txt" style="margin-top:70px">どれも無料。スマホひとつで、すぐ占えます。</p>
  {foot()}</div>''')
# 2〜4 3つの占い
INFO = [("suuhi", "01 ｜ 無料・30秒", "仕事とお金の数秘診断", "生年月日を足すだけで、あなたは9匹のどれかに。<br>稼ぎ方のクセ、9タイプとの相性、<br>お金を使っていい日までわかります。"),
        ("aura", "02 ｜ 無料・1分", "魂の色診断", "8つの問いに答えると、<br>あなたの魂の色（オーラ）が浮かびあがります。<br>縁の結び方、8色との相性、今夜のことばまで。"),
        ("tarot", "03 ｜ 無料・毎日1枚", "福めくりタロット", "招き猫がタロットを1枚めくる、1日1回の占い。<br>今日のことば、やるといいこと、<br>引いた札は図鑑にたまります。")]
for k, tag, name, desc in INFO:
    pages.append(f'''<div class="cv"><div class="stars"></div>
      <p class="eyebrow">{tag}</p>
      <p class="serif" style="font-size:66px;margin-top:18px">{name}</p>
      <img class="ogp" src="{OGP[k]}">
      <p class="txt">{desc}</p>
      {foot()}</div>''')
# 5 予告
pages.append(f'''<div class="cv" style="justify-content:center;padding-bottom:120px"><div class="stars"></div>
  <p class="eyebrow">COMING SOON</p>
  <div class="c q" style="width:300px;height:480px;margin-top:40px"><b style="font-size:190px">？</b></div>
  <p class="serif" style="font-size:64px;line-height:1.5;text-align:center;margin-top:56px">新しい診断を、<br>準備しています。</p>
  <p class="txt" style="margin-top:20px">公開したら、ここでお知らせします。</p>
  <p class="pill">フォローして、待っていてください</p>
  {foot("近日公開")}</div>''')

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for i, html in enumerate(pages, 1):
        pg.set_content(f"<style>{CSS}</style>{html}"); pg.wait_for_timeout(250)
        pg.locator(".cv").screenshot(path=f"{out}/teaser_{i}.png")
    b.close()
print("ok")
