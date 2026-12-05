# おみくじの結果ページ（Xのカード画像用）を作る。サイトのURLが変わったら SITE を直して実行し直す
import sys, os
SITE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'https://itobackoffice.github.io'
R = [('daikichi','大吉','作った仕組みが、ぜんぶ思いどおりに回る年。'),
     ('chukichi','中吉','小さな自動化が、じわじわ効いてくる年。'),
     ('shokichi','小吉','あわてず確かめれば、だいじょうぶな年。'),
     ('kichi','吉','人に頼ると、運が開ける年。'),
     ('suekichi','末吉','春までは助走。後半から、ぐんぐん追い上げる年。'),
     ('kyo','凶','静かなときこそ確かめよう。凶は伸びしろ！')]
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, '..', 'omikuji', 'r')
os.makedirs(out, exist_ok=True)
for k, t, msg in R:
    title = f'2027年の仕事運は【{t}】｜ねいろとテレビくんの仕事運おみくじ'
    img = f'{SITE}/omikuji/share/{k}.jpg'
    url = f'{SITE}/omikuji/r/{k}.html'
    html = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{msg} あなたも2027年の仕事運を占ってみよう。">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{msg} あなたも2027年の仕事運を占ってみよう。">
<meta property="og:image" content="{img}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{img}">
<meta http-equiv="refresh" content="0; url=../">
<link rel="canonical" href="{SITE}/omikuji/">
</head><body style="font-family:sans-serif;text-align:center;padding:40px">
<p><a href="../">おみくじを引きに行く</a></p>
</body></html>
'''
    open(os.path.join(out, f'{k}.html'), 'w', encoding='utf-8').write(html)
print('ok', SITE)

# ゲームのページにもカード画像を入れる
import re
gp = os.path.join(here, '..', 'omikuji', 'index.html')
g = open(gp, encoding='utf-8').read()
block = f"""<!--OGP-->
<meta name="description" content="ねいろとテレビくんの、2027年の仕事運おみくじ。ボタンを押して、今年の仕事運を占ってみよう。">
<meta property="og:type" content="website">
<meta property="og:title" content="2027年 仕事運おみくじ｜ねいろとテレビくん">
<meta property="og:description" content="ボタンを押して、今年の仕事運を占ってみよう。">
<meta property="og:image" content="{SITE}/omikuji/share/daikichi.jpg">
<meta property="og:url" content="{SITE}/omikuji/">
<meta name="twitter:card" content="summary_large_image">
<!--/OGP-->"""
g = re.sub(r'<!--OGP-->.*?<!--/OGP-->', block, g, flags=re.S)
open(gp, 'w', encoding='utf-8').write(g)
