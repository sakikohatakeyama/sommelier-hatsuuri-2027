# index.html を作る。商品・価格を変えるときはここを直して python3 _build.py
import math,urllib.parse as U
SHOP='https://www.rakuten.co.jp/sommelier/'
item=lambda i:f'https://item.rakuten.co.jp/sommelier/{i}/'
# お気に入り登録用の商品番号（商品を足すときは商品ページの iid= の番号を追加）
IID={'goods-01500': '10012187', 'goods-01520': '10012215', 'goods-01599': '10012305', 'goods-01603': '10012306', 'goods-01646': '10012356', 'goods-01649': '10012382', 'goods-01797': '10012833', 'goods-01829': '10012873', 'goods-01918': '10013291', 'goods-01931': '10013421', 'goods-045': '10010145', 'goods-109': '10010230', 't-fal-164': '10010216', 't-fal-345': '10012091', 't-fal-370': '10012173', 't-fal-433': '10012883', 't-fal-536': '10013453', 't-fal-537': '10013452', 't-fal-539': '10013451', 'ymj-00971': '10011147', 'ymj-01021': '10011389', 'ymj-01044': '10011325', 'ymj-01130': '10011453'}
def btns(i,nm,t='購入する'):
    return f'''<div class="cb"><a class="buy" href="{item(i)}" target="_blank" rel="noopener" aria-label="{nm} {t}">{t}</a><a class="fav" href="https://my.bookmark.rakuten.co.jp/?func=reg&amp;svid=101&amp;shop_bid=333706&amp;iid={IID[i]}&amp;itype=1" target="_blank" rel="noopener" aria-label="{nm} お気に入りに登録"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5S3 15 3 8.8A4.8 4.8 0 0 1 12 6.600a4.800 4.800 0 0 1 9 2.200C21 15 12 20.500 12 20.500z"/></svg>お気に入り</a></div>'''
def card(i,br,nm,sub,pr,pt=None):
    alt=nm.replace('<wbr>','')
    y='〜' if pr.endswith('~') else ''
    # 価格が変動する商品は価格を '' にする（ページで確認の表示になる）
    prh=f'<span class="pr"><b>{pr.rstrip("~")}</b><span class="u"><small>税込</small>円{y}</span></span>' if pr else '<span class="ck">価格は商品ページでご確認ください</span>'
    return f'''<div class="card"><a class="ci" href="{item(i)}" target="_blank" rel="noopener"><img src="img/items/{i}.jpg" width="480" height="480" alt="{br} {alt}" loading="lazy"><span class="br">{br}</span><span class="nm">{nm}</span><span class="sub">{sub}</span>{prh}</a>{btns(i,alt)}</div>'''
def sec(id,h,lead,cards,cls='',more=None):
    m=f'<a class="btn ghost" href="{more[1]}" target="_blank" rel="noopener">{more[0]}</a>' if more else ''
    return f'<section class="sec {cls}" id="{id}"><h2>{h}</h2><p class="lead">{lead}</p><div class="grid">{"".join(card(*c) for c in cards)}</div>{m}</section>'
S=lambda k:f'https://search.rakuten.co.jp/search/mall/{U.quote(k)}/?sid=333706'
def fuku(i,nm,sub,items,note,pr):
    li=''.join(f'<li>{x}</li>' for x in items)
    fp=f'<p class="fp"><b>{pr}</b>円<small>税込</small></p>' if pr else '<p class="ck">価格は商品ページでご確認ください</p>'
    n=f'<p class="fnote">{note}</p>' if note else ''
    return f'''<article class="fk"><a href="{item(i)}" target="_blank" rel="noopener"><img src="img/fuku-{i[-3:]}.jpg" width="1000" height="1000" alt="ティファール福袋 {nm}" loading="lazy"></a><div class="fb"><h3>{nm}<small>{sub}</small></h3><ul>{li}<li class="toku">特典 T-fal ぷくぷくシール</li></ul>{n}{fp}{btns(i,'ティファール福袋 '+nm)}</div></article>'''
# 梅の花（5枚の円の外周）
pet=lambda r:''.join(f'<circle cx="{100+math.sin(k*2*math.pi/5)*50:.1f}" cy="{102-math.cos(k*2*math.pi/5)*50:.1f}" r="{r}"/>' for k in range(5))+f'<circle cx="100" cy="102" r="{r}"/>'
flower=f'''<div class="ume" id="ume"><a href="#fukubukuro"><svg viewBox="0 0 200 200" role="img" aria-label="福袋2027 一覧はこちら"><g fill="#fff">{pet(47)}</g><g fill="#d7000f">{pet(41)}</g><g fill="#fff" text-anchor="middle" font-weight="900"><text x="100" y="92" font-size="35">福袋</text><text x="100" y="126" font-size="35" class="en">2027</text><text x="100" y="148" font-size="15" font-weight="700">一覧はこちら</text></g></svg></a></div>'''
nav=[('fukubukuro','ティファール福袋'),('point10','ポイント10倍アイテム'),('tfal','ティファール人気セット'),('winter','冬のあったかアイテム'),('tower','tower 人気アイテム'),('entry','ポイントアップ祭エントリー'),('brand','ブランドから探す')]
navh=''.join(f'<a href="#{a}">{b}</a>' for a,b in nav)
P10=[('goods-01829','ラッセルホブス','エアフライオーブン','3L・ノンフライ調理','16,500~',10),('goods-01649','ラッセルホブス','電動ミル ソルト＆ペッパー','ミニ・2本セット','8,800',10),('goods-01646','コレール','フライパン 28cm','ガラス蓋付き','14,300~',10),('goods-01500','コレール','IHフライパン 26cm','ガラス蓋付き','13,200~',10),('goods-01603','トフィー','オーブントースター ミニ','1枚焼き','5,500',10),('goods-01599','トフィー','電気ケトル 0.8L','給湯ロック付き','5,500',10),('goods-045','トフィー','オーブントースター','レトロなデザイン','7,920',10),('goods-109','トフィー','ハーフ<wbr>ホットサンド<wbr>メーカー','食パン1枚で作れる','4,400~',10)]
TF=[('t-fal-433','ティファール','インジニオ・ネオ IHパレット 10点セット','IH・ガス火対応',''),('t-fal-345','ティファール','インジニオ・ネオ IHチャコールグレー 8点セット','IH・ガス火対応',''),('t-fal-164','ティファール','IHステンレス・アンリミテッド 9点セット','IH・ガス火対応',''),('t-fal-370','ティファール','スチーム アンド ミスト L','8L・加湿器','')]
WI=[('goods-01520','アラジン','グラファイトフレームヒーター','AEH-GF80B','29,980'),('goods-01797','象印','スチーム式加湿器 EE-DG50','木造8畳・洋室13畳',''),('goods-01931','象印','スチーム式加湿器 EE-DG35','木造6畳・洋室10畳',''),('goods-01918','ラッセルホブス','キュービック<wbr>ホットプレート','たこ焼き・波形・平面','13,200',10)]
TW=[('ymj-01021','山崎実業 tower','折り畳み室内物干し','部屋干しに','12,100~',5),('ymj-01130','山崎実業 tower','キッチン家電下引き出し','スライドテーブル付き','12,650',5),('ymj-01044','山崎実業 tower','隠せる調味料ラック 2段','キッチン収納','15,950',5),('ymj-00971','山崎実業 tower','マグネット風呂イス','座面高さ25cm','4,620',5)]
BR=[('tower','tower','山崎実業 タワー'),('tfal','ティファール','ティファール'),('russell','ラッセルホブス','ラッセルホブス'),('toffy','トフィー','トフィー'),('aladdin','アラジン','アラジン'),('twinbird','ツインバード','ツインバード'),('rin','RIN','リン'),('cado','cado','cado')]
FX=open('_banner/fx.js').read()
html=f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>新春初売 ポイントアップ祭｜家具のソムリエ</title>
<meta name="description" content="家具のソムリエの新春初売。店内ポイント最大10倍、ティファール福袋あり。2027年1月1日（金）0:00〜1月3日（日）23:59。">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&family=Jost:wght@600;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="style.css?v=32"></head><body id="top">
<aside class="rail l"><img class="lg" src="img/logo.svg" width="270" height="50" alt="家具のソムリエ"><div class="panel hi"><img class="hitsuji" src="img/sheep-2027-v2.png" width="387" height="771" alt="HAPPY NEW YEAR 2027"></div><img class="lt" src="img/left-hatsuuri.png" width="946" height="752" alt="新春 2027 初売り 1/1（金）2（土）3（日）"><div class="panel ten"><p>店内ポイント</p><p class="big"><i>最大</i><b>10</b><i>倍</i></p></div></aside>
<aside class="rail r"><div class="panel menu"><nav>{navh}</nav></div></aside>
<main>
<header class="top"><a href="{SHOP}"><img src="img/logo.svg" width="270" height="50" alt="家具のソムリエ"></a><button class="hb" type="button" aria-label="メニューを開く" aria-expanded="false" aria-controls="spnav"><i></i><i></i><i></i></button><nav class="spnav" id="spnav" aria-label="メニュー">{navh}</nav></header><div class="spbg"></div>
<h1><img src="img/fv-6.jpg" width="1300" height="1705" alt="家具のソムリエ 2027 新春初売り ポイントアップ祭 1/1（金）0:00〜1/3（日）23:59"></h1>
<div class="offers"><div><p>店内ポイント最大</p><p class="of"><b>10</b>倍</p></div><div><p>ティファール</p><p class="of fk">福袋あり</p></div></div>
<p class="cdbar" data-cd></p>
<section class="sec red" id="fukubukuro"><h2>ティファール福袋</h2><p class="lead">中身がわかるから選びやすい。人気家電をまとめた福袋です。</p>
{fuku('t-fal-539','朝食セット','スノーホワイト',['メゾン コーヒーメーカー','ポップアップトースター'],'','')}
{fuku('t-fal-536','炊飯器＆片手圧力鍋','セット',['ザ・ライス 遠赤外線IH炊飯器 5.5合','セキュア トレンディ 6.2L'],'炊飯器の色は商品ページで選べます','')}
{fuku('t-fal-537','炊飯器＆ステンレス9点','セット',['ザ・ライス 遠赤外線IH炊飯器 5.5合','インジニオ・ネオ IHステンレス セット9'],'炊飯器の色は商品ページで選べます','')}
</section>
{sec('point10','<span class="h10"><i>ポイント</i><b>10</b><i>倍</i></span>アイテム','店内のポイント10倍アイテムを集めました。',P10,'cream')}
{sec('tfal','ティファール人気セット','新しい年に、フライパンも新しく。',TF,'red',('ティファールをもっと見る',S('ティファール')))}
{sec('winter','冬のあったかアイテム','暖房・加湿器・ホットプレートでおうち時間を快適に。',WI,'cream')}
{sec('tower','tower 人気アイテム','お部屋がすっきり片づく収納。ポイント5倍です。',TW,'',('towerをもっと見る',S('山崎実業 タワー')))}
<section class="sec red entry" id="entry"><h2>お買い物の前に<br>エントリー</h2><p class="lead">楽天市場「新春ポイントアップ祭」は<br>エントリーが必要です。</p><dl><div><dt>期間</dt><dd>1/1（金）0:00〜1/3（日）23:59</dd></div><div><dt>対象</dt><dd>期間中のお買い物合計<br>5,000円（税込）以上</dd></div><div><dt>獲得上限</dt><dd>5,000ポイント（期間限定ポイント）</dd></div></dl><p class="warn">エントリー前のお買い物は対象になりません。</p><a class="btn gold" href="https://event.rakuten.co.jp/newyear/campaign/pointup/" target="_blank" rel="noopener">エントリーページへ</a></section>
<section class="sec" id="brand"><h2>ブランドから探す</h2><div class="brs">{"".join(f'<a href="{S(k)}" target="_blank" rel="noopener"><img src="img/brand/brand1000_{f}.jpg" width="500" height="500" alt="" loading="lazy">{n}</a>' for f,n,k in BR)}</div></section>
<footer><ul><li>ポイント倍率は商品により異なります。各商品ページでご確認ください。</li><li>価格・在庫・ポイント倍率は予告なく変更になる場合があります。</li><li>福袋は在庫がなくなり次第、終了します。</li></ul><a class="btn" href="{SHOP}">ショップトップへ</a><img src="img/logo-white.svg" width="270" height="50" alt="家具のソムリエ"></footer>
</main><canvas id="fx" aria-hidden="true"></canvas>{flower}
<script>
(function(){{
 var s=new Date('2027-01-01T00:00:00+09:00'),e=new Date('2027-01-04T00:00:00+09:00'),els=document.querySelectorAll('[data-cd]');
 function t(){{var n=new Date(),ny=n>=s||/[?&]ny\\b/.test(location.search);document.documentElement.classList.toggle('ny',ny);var to=n<s?s:e,d=Math.floor((to-n)/1000),h;
  if(n>=e)h='新春初売は終了しました';
  else{{var p=function(x){{return('0'+x).slice(-2)}};h='<span>'+(n<s?'開始まで':'終了まで')+'</span> <b>'+Math.floor(d/86400)+'</b>日<b>'+p(Math.floor(d/3600)%24)+'</b>時間<b>'+p(Math.floor(d/60)%60)+'</b>分<b>'+p(d%60)+'</b>秒'}}
  els.forEach(function(x){{x.innerHTML=h}})}}
 t();setInterval(t,1000);
 // 左の羊は2027/1/1 0:00から表示（確認用: URLの末尾に ?ny）
 var u=document.getElementById('ume'),f=document.getElementById('fukubukuro');
 // 福袋のコーナーを見ている間は隠す
 function k(){{var r=f.getBoundingClientRect(),h=innerHeight;u.classList.toggle('off',r.top<h*.5&&r.bottom>h*.3)}}
 addEventListener('scroll',k,{{passive:true}});addEventListener('resize',k);k();
}})();
</script>
<script>
(function(){{var d=document,r=d.documentElement,b=d.querySelector('.hb');
function set(o){{r.classList.toggle('mo',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'メニューを閉じる':'メニューを開く')}}
b.addEventListener('click',function(){{set(!r.classList.contains('mo'))}});
d.querySelector('.spbg').addEventListener('click',function(){{set(false)}});
d.querySelector('.spnav').addEventListener('click',function(e){{if(e.target.closest('a'))set(false)}});
d.addEventListener('keydown',function(e){{if(e.key==='Escape'&&r.classList.contains('mo')){{set(false);b.focus()}}}});
}})();
</script><script>
{FX}</script></body></html>'''
open('index.html','w').write(html)
