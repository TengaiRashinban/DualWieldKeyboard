"""公開サイトの 6 枚（日本語 .ja.html・英語は無印）を作る。

元は tools/shell.ja.html（地形・自機・ロゴ・キーボードの絵の部品と、日本語のトップの中身）。
英語のトップ・サポート・プライバシーの文は、このファイルの中にある。文を直したら、作り直してコミットする:

    /Applications/Xcode.app/Contents/Developer/usr/bin/python3 -I tools/build.py

（このリポジトリのいちばん上で走らせる。引数で元と出力先を替えられる: build.py <元の html> <出力先>）
"""
import sys, re, os
here = os.path.dirname(os.path.abspath(__file__))
mock = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'shell.ja.html')
dst = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(here)
shell = open(mock, encoding='utf-8').read()
# キーボードの絵の座標（アプリの配置のコードから tools/dump_boards.swift で書き出した物。README）
shell = shell.replace('{BOARDS}', open(os.path.join(here, 'boards.json'), encoding='utf-8').read().strip())

# ---- 共通の直し（公開用） ----
shell = re.sub(r'<!--\n  モック。公開しない。.*?-->\n', '', shell, flags=re.S)
shell = shell.replace("drawLogo(document.getElementById('logo'), 'DUAL WIELD', 12);\n  drawLogo(document.getElementById('logo2'), 'KEYBOARD', 8);",
  "if (document.getElementById('logo')) {\n    drawLogo(document.getElementById('logo'), 'DUAL WIELD', 12);\n    drawLogo(document.getElementById('logo2'), 'KEYBOARD', 8);\n  }")
shell = shell.replace("if (e.isIntersecting) hud.textContent = 'AREA ' + e.target.dataset.area;",
  "if (e.isIntersecting) hud.textContent = e.target.dataset.hud || ('AREA ' + e.target.dataset.area);")
shell = shell.replace('    position: relative; z-index: 1; background: #000;', '    position: relative; z-index: 3; background: #000;')
shell = shell.replace('  footer a { color: #ddd; }', '  footer a { color: #ddd; }\n  footer .legal { flex-basis: 100%; font-size: 11px; color: #888; letter-spacing: .02em; }')
shell = shell.replace('<a class="tag" href="#top">', '<a class="tag" href="{HOME}#top">')
assert '{HOME}' in shell

def page(lang, title, hud, nav_prefix, main, footer, switch_href, switch_label):
    s = shell.replace('<html lang="ja">', f'<html lang="{lang}">')
    s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', s)
    s = s.replace('<span id="hud-area">AREA 00</span>', f'<span id="hud-area">{hud}</span>')
    s = s.replace('{HOME}', nav_prefix)
    store, store_url = ('App Store で見る', 'https://apps.apple.com/jp/app/id6838662981') if lang == 'ja' else ('View on the App Store', 'https://apps.apple.com/us/app/id6838662981')
    nav = f'''<nav>
    <a href="{nav_prefix}#feature">FEATURE</a>
    <a href="{nav_prefix}#setup">READY</a>
    <a href="{nav_prefix}#practice">PRACTICE</a>
    <a href="{nav_prefix}#faces">FACES</a>
    <a href="{nav_prefix}#game">BONUS</a>
    <a href="{nav_prefix}#price">PRICE</a>
    <a class="lang" href="{switch_href}" lang="{'en' if lang == 'ja' else 'ja'}">{switch_label}</a>
    <a class="store" href="{store_url}">{store}</a>
  </nav>'''
    s = re.sub(r'<nav>.*?</nav>', nav, s, flags=re.S)
    s = re.sub(r'<main>.*?</main>', main.strip(), s, flags=re.S)
    s = re.sub(r'<footer>.*?</footer>', footer.strip(), s, flags=re.S)
    return s

EULA = 'https://www.apple.com/legal/internet-services/itunes/dev/stdeula/'
def footer(lang):
    if lang == 'ja':
        return f'''<footer>
  <span>DUAL WIELD KEYBOARD · © 2026 Tengaira (Hideto Minegishi)</span>
  <a href="support.ja.html">サポート</a>
  <a href="privacy.ja.html">プライバシーポリシー</a>
  <a href="{EULA}">利用規約（Apple 標準 EULA）</a>
  <span class="legal">iPad、iPhone は、米国およびその他の国で登録された Apple Inc. の商標です。App Store は、米国およびその他の国で登録された Apple Inc. のサービスマークです。</span>
</footer>'''
    return f'''<footer>
  <span>DUAL WIELD KEYBOARD · © 2026 Tengaira (Hideto Minegishi)</span>
  <a href="support.html">Support</a>
  <a href="privacy.html">Privacy Policy</a>
  <a href="{EULA}">Terms of Use (Apple Standard EULA)</a>
  <span class="legal">iPad and iPhone are trademarks of Apple Inc., registered in the U.S. and other countries. App Store is a service mark of Apple Inc., registered in the U.S. and other countries.</span>
</footer>'''

# ---- トップ ----
ja_main = re.search(r'<main>.*?</main>', shell, re.S).group(0)

en_main = '''<main>
  <section id="top" data-area="00">
    <div class="title">
      <canvas id="logo" role="img" aria-label="DUAL WIELD"></canvas>
      <canvas id="logo2" role="img" aria-label="KEYBOARD"></canvas>
      <h1>Dual Wield Keyboard</h1>
    </div>
    <div class="cover-board" role="img" aria-label="Pictures of the keyboard: digits on the left with QWERTY on the right, and QWERTY split across both sides">
      <div class="board" data-face="en-qwerty" data-cands="hello,help,held"></div>
      <div class="board" data-face="en-split" data-cands="hello,help,held"></div>
    </div>
    <p class="lead"><b class="nw">Duo or iPad: type with both hands.</b><br><span class="nw">Type with one thumb,</span> <span class="nw">pick the word with the other.</span><br><span class="nw">A firm hold,</span> <span class="nw">steady typing.</span></p>
    <div class="blink">SCROLL TO START</div>
  </section>

  <section id="twin" data-area="00" data-hud="TWIN FIRE">
    <div class="area">TWIN FIRE · <b>DUAL WIELD</b></div>
    <h2>Like a game pad,<br>fire with both hands<span class="dot">.</span></h2>
    <p class="lead">Both thumbs fire off the letters, with the same flick keys on each side. Suggestions sit in the middle, in reach of either thumb. Grip both edges like a controller and hammer the keys with both hands.</p>
    <div class="pads">
      <div class="pad left" data-side="left"><div class="stick"></div><div class="label">LEFT<small>FIRE · TYPE</small></div></div>
      <div class="pad right" data-side="right"><div class="stick"></div><div class="label">RIGHT<small>FIRE · TYPE</small></div></div>
    </div>
    <p class="try">TRY IT — Tap the left or right side of the screen to fire that side's cannon. On a keyboard, use your left-hand and right-hand keys.</p>
  </section>

  <section id="feature" data-area="01">
    <div class="area">AREA <b>01</b> · DUAL WIELD</div>
    <h2>Hold tight.<br>Type with both thumbs<span class="dot">.</span></h2>
    <div class="split">
      <div class="points">
        <div class="point"><h3>Keep your grip</h3><p>Letter keys sit at both edges, by your thumbs. Suggestions sit in the middle.</p></div>
        <div class="point"><h3>Both sides at work</h3><p>Type with either thumb. Choose flick or QWERTY, Japanese or English, for each side.</p></div>
        <div class="point"><h3>Right- or left-handed</h3><p>With QWERTY on one side only, swap the sides with one key.</p></div>
      </div>
    </div>
    <div class="screen big">
      <div class="field">hel</div>
      <div class="board" data-face="en-qwerty" data-cands="hello,help,held" data-hl="hello" data-thumbs="1"></div>
    </div>
  </section>

  <section id="setup" data-area="02">
    <div class="area">AREA <b>02</b> · READY</div>
    <h2>Three steps to get ready<span class="dot">.</span></h2>
    <div class="row three">
      <div class="panel step"><div class="no">SETUP 1 / 3</div><h3>Turn it on in Settings</h3>
        <p>Go to Settings → General → Keyboard → Keyboards → Add New Keyboard, and choose Dual Wield Keyboard.</p>
        <div class="goal"><span>WHEN IT WORKS</span><div class="switch">Dual Wield Keyboard<i></i></div></div></div>
      <div class="panel step"><div class="no">SETUP 2 / 3</div><h3>Touch and hold 🌐, then pick it</h3>
        <p>In any text field, touch and hold the globe key, then pick Dual Wield Keyboard from the list.</p>
        <div class="goal"><span>WHEN IT WORKS</span><div class="board" data-face="en-qwerty"></div></div></div>
      <div class="panel step"><div class="no">SETUP 3 / 3</div><h3>Left-handed on QWERTY? Press ⇄</h3>
        <p>⇄ appears when only one side is QWERTY. Each press swaps the sides. The keyboard remembers your choice.</p>
        <div class="goal"><span>LEFT-HANDED</span><div class="board" data-face="en-qwerty-mirror"></div></div></div>
    </div>
    <p class="note">No network access. No Full Access. Japanese conversion runs on your device. The words you pick are remembered on your device only, never sent anywhere, and you can erase them any time.</p>
  </section>

  <section id="practice" data-area="03">
    <div class="area">AREA <b>03</b> · PRACTICE</div>
    <h2>Type “hel”,<br>then pick “hello”<span class="dot">.</span></h2>
    <p class="lead">Type h, e, l with one thumb. With the other, tap the suggestion “hello”.</p>
    <div class="practice"><span class="ok">h</span><span class="ok">e</span><span class="ok">l</span><b>→</b><span class="ok">hello</span><em>✓ Done</em></div>
    <div class="screen">
      <div class="field">hel</div>
      <div class="board" data-face="en-qwerty" data-cands="hello,help,held" data-hl="hello" data-thumbs="1"></div>
    </div>
  </section>

  <section id="faces" data-area="04">
    <div class="area">AREA <b>04</b> · FOUR FACES</div>
    <h2>Switch each side<br>on its own<span class="dot">.</span></h2>
    <div class="row two">
      <div class="face"><div class="no">Japanese · Flick</div><div class="board" data-face="ja-flick" data-cands="今日は,京は,きょうは" data-thumbs="1"></div></div>
      <div class="face"><div class="no">Japanese · Romaji on the right</div><div class="board" data-face="ja-qwerty" data-cands="今日は,京は,きょうは" data-thumbs="1"></div></div>
      <div class="face"><div class="no">English · Flick (tap for digits)</div><div class="board" data-face="en-flick" data-cands="hello,help,held" data-thumbs="1"></div></div>
      <div class="face"><div class="no">English · QWERTY split across both sides</div><div class="board" data-face="en-split" data-cands="hello,help,held" data-thumbs="1"></div></div>
    </div>
    <div class="legend">
      <div><kbd>あ/A</kbd>Japanese or English, on that side</div>
      <div><kbd class="big">⌨︎</kbd>Flick or QWERTY (one key per side)</div>
      <div><kbd>⇄</kbd>Swaps the sides (when only one is QWERTY)</div>
      <div><kbd>123</kbd>Digits, on that side. 記 switches to symbols.</div>
      <div><kbd>#+=</kbd>Symbols, on that side (English flick)</div>
    </div>
  </section>

  <section id="game" data-area="05">
    <div class="area">AREA <b>05</b> · BONUS STAGE</div>
    <h2>Build one sentence,<br>stage by stage<span class="dot">.</span></h2>
    <p class="lead">The first-run guide ends with a small game. Add one piece at a time until you finish the sentence, then type it in the final against your own record.</p>
    <div class="stages">
      <div class="stage on"><small>STAGE 1</small>Meet me at<em>Type letters</em></div>
      <div class="stage"><small>STAGE 2</small>+7<em>Tap a number</em></div>
      <div class="stage final"><small>FINAL</small>Timed<em>Type the whole sentence against the clock</em></div>
    </div>
    <div class="prompt">Meet me at <b>7</b> for <b>2</b> cups of tea</div>
    <div class="row" style="max-width:900px;margin-top:28px"><div class="panel"><div class="no">JAPANESE BONUS</div><h3>Addresses from postal codes</h3><p>Type a 7-digit Japanese postal code to get the address as a suggestion.</p></div></div>
  </section>

  <section id="price" class="coin" data-area="06">
    <div class="area">AREA <b>06</b> · INSERT COIN</div>
    <div class="credit">$3.99<small> · one-time</small></div>
    <div class="sub">1 COIN · Buy once · No subscription<br>For iPad and iPhone Duo (OS version 27.2 or later)</div>
    <div><a class="start" href="https://apps.apple.com/us/app/id6838662981">View on the App Store</a></div>
  </section>
</main>'''

# ---- サポート ----
def panel(no, h, p): return f'      <div class="panel"><div class="no">{no}</div><h3>{h}</h3><p>{p}</p></div>\n'
def sub_main(sections):
    out = '<main>\n'
    for i, (hud, area, h2, lead, panels, extra) in enumerate(sections):
        pad = 'padding-top:140px;' if i == 0 else ''
        out += f'''  <section data-area="S{i+1}" data-hud="{hud}" style="min-height:auto;{pad}">
    <div class="area">{area}</div>
    <h2>{h2}<span class="dot">{'。' if hud.isascii() and False else '{DOT}'}</span></h2>
'''
        if lead: out += f'    <p class="lead">{lead}</p>\n'
        if panels: out += '    <div class="row" style="max-width:900px">\n' + ''.join(panel(*x) for x in panels) + '    </div>\n'
        out += extra + '  </section>\n'
    return out + '</main>'

MAIL = '<a href="mailto:contact@tengaira.com" style="color:inherit">contact@tengaira.com</a>'
sup_ja = sub_main([
 ('SUPPORT', 'SUPPORT · <b>CONTINUE?</b>', 'お気軽に、<br>ご連絡ください', 'ご質問、不具合のご報告、ご意見をお待ちしています。日本語でも英語でもかまいません。',
  [('CONTACT', MAIL, '不具合のときは、お使いの機種（iPad の型・iPhone Duo）、OS の版、縦か横か、どの面で起きたかを添えてください。'),
   ('提供者', 'Tengaira（Hideto Minegishi）', 'Dual Wield Keyboard は、日本の App Store で、600 円の買い切りで提供します。')], ''),
 ('SUPPORT', 'HOW TO PLAY', 'よくある質問', '',
  [('Q1 · 入れ方', 'キーボードが出てきません。', '設定 → 一般 → キーボード → キーボード → 新しいキーボードを追加 から、Dual Wield Keyboard を選んでください。そのあと、文字を打つ欄でキーボードの地球儀を長押しし、一覧から Dual Wield Keyboard を選びます。アプリの「使い方と設定の手順を見る」でも同じ手順を見られます。'),
   ('Q2 · フルアクセス', '「フルアクセスを許可」は入れるべきですか？', '入れなくてかまいません。このキーボードはフルアクセスを求めず、なしですべての働きが使えます。'),
   ('Q3 · 左利き', '左手で打ちたい。', 'かなのフリックは、左右に同じキーがあるので、どちらの親指でも打てます。片側だけをローマ字（QWERTY）にしたときは、間に出る ⇄ を押すと、左右が入れ替わります。キーボードが覚えているので、次からもそのままです。'),
   ('Q4 · 変換', 'よく使う言葉は覚えますか。消せますか。', '覚えます。選んだ言葉を、読みといっしょに、端末の中だけに覚えて、次から前に出します。外へは送りません。パスワード・メール・URL・数字の欄では覚えません。消すには、空いている候補の場所を 0.8 秒ほど長押しして、「学習をすべて消す」を選びます。覚えた候補を長押しすると、その 1 件だけを忘れます。'),
   ('Q5 · 打った字', '打った字は、どこかへ送られますか？', '送られません。キーボードは通信をせず、かな漢字変換も端末の中で行います。くわしくはプライバシーポリシーをご覧ください。'),
   ('Q6 · 地球儀', 'キーボードの中に地球儀がありません。', '地球儀をキーボードの下に出す機種では、そちらの地球儀を使ってください。その機種では、キーボードの中には出しません。'),
   ('Q7 · 支払いと返金', '支払いと返金は？', '代金は App Store で払います。月額や追加の購入はありません。返金は Apple が扱うので、reportaproblem.apple.com からお申し込みください。')], ''),
 ('PRIVACY', 'PRIVACY', 'データの扱い', '', [], '    <div style="margin-top:32px"><a class="start" href="privacy.ja.html">プライバシーポリシーを読む →</a></div>\n'),
]).replace('{DOT}', '。')

sup_en = sub_main([
 ('SUPPORT', 'SUPPORT · <b>CONTINUE?</b>', 'Questions?<br>Just ask', 'Questions, bug reports, and feedback are all welcome, in English or Japanese.',
  [('CONTACT', MAIL, 'For a bug, please include your device (which iPad, or iPhone Duo), the OS version, portrait or landscape, and which layout you were using.'),
   ('PROVIDED BY', 'Tengaira (Hideto Minegishi)', 'Dual Wield Keyboard is a one-time purchase of $3.99 on the App Store.')], ''),
 ('SUPPORT', 'HOW TO PLAY', 'Frequently asked questions', '',
  [('Q1 · SETUP', 'The keyboard doesn’t show up.', 'Go to Settings → General → Keyboard → Keyboards → Add New Keyboard, and choose Dual Wield Keyboard. Then, in any text field, touch and hold the globe key and pick Dual Wield Keyboard from the list. The app’s setup guide walks through the same steps.'),
   ('Q2 · FULL ACCESS', 'Should I turn on “Allow Full Access”?', 'No need. The keyboard never asks for Full Access, and every feature works without it.'),
   ('Q3 · LEFT-HANDED', 'I want to type with my left hand.', 'The flick keys are the same on both sides, so either thumb can type. When only one side is QWERTY, press the ⇄ that appears between the pads to swap the sides. The keyboard remembers your choice.'),
   ('Q4 · CONVERSION', 'Does it learn my words? Can I erase them?', 'Yes. It remembers the words you pick, with their readings, on your device only, and offers them first next time. Nothing is sent anywhere. It doesn’t learn in password, email, URL, or number fields. To erase it, touch and hold an empty suggestion slot for about 0.8 seconds and choose “Erase all learning”. Touch and hold a learned suggestion to forget just that one.'),
   ('Q5 · WHAT YOU TYPE', 'Is what I type sent anywhere?', 'No. The keyboard never uses the network, and Japanese conversion runs on your device. See the Privacy Policy for details.'),
   ('Q6 · GLOBE KEY', 'There’s no globe key on the keyboard.', 'On devices that show a globe key below the keyboard, use that one. On those devices the keyboard doesn’t show its own.'),
   ('Q7 · PAYMENT AND REFUNDS', 'How do payment and refunds work?', 'You pay once on the App Store. There’s no subscription and nothing else to buy. Refunds are handled by Apple at reportaproblem.apple.com.')], ''),
 ('PRIVACY', 'PRIVACY', 'Your data', '', [], '    <div style="margin-top:32px"><a class="start" href="privacy.html">Read the Privacy Policy →</a></div>\n'),
]).replace('{DOT}', '.')

pri_ja = sub_main([
 ('PRIVACY', 'PRIVACY POLICY · 2026-12-22 から適用', '打った字は、<br>端末から出ない',
  'Dual Wield Keyboard（本体アプリとキーボード）が扱うデータについて書きます。提供者は Tengaira（Hideto Minegishi）です。',
  [('01 · 集めるデータ', 'ありません。', '本体アプリもキーボードも、通信をしません。打った字・読み・確定した言葉・使い方の記録を、端末の外へ送ることはありません。分析や広告のための道具も入っていません。'),
   ('02 · フルアクセス', '求めません。', 'キーボードは「フルアクセスを許可」なしで働きます。そのため、キーボードは通信できません。'),
   ('03 · 変換', '端末の中だけで。', 'かな漢字変換は、アプリに入っている Mozc と辞書で、端末の中で行います。Mozc 自身は学習しません。選んだ言葉は、読みといっしょに、キーボードの中だけに覚えます（端末の外へは送りません。パスワード・メール・URL・数字の欄では覚えません）。いつでも、キーボードの中で消せます。'),
   ('04 · 端末に残すもの', '設定と、変換の学習と、ゲームの記録。', 'キーボード: 左右の入れ替え、画面の広さごとに、左右それぞれで選んだ打ち方（フリックか QWERTY）、変換の設定のファイル、変換の学習の記録（選んだ言葉・その読み〔20 字まで〕・使った回数と日時。3000 件まで、最後に使ってから 180 日で消える。バックアップには含めない）。本体アプリ: はじめての案内を終えたか、早打ちのゲームの自己ベスト（秒）と区切りの時刻、面をクリアしたか。変換の学習の記録は、あなたが選んだ言葉とその読みを含みます。ほかは、あなたが打った文を含みません。'),
   ('05 · 第三者', '渡しません。', 'データを第三者に渡すことはありません。購入と支払いは App Store で行われ、Apple のプライバシーポリシーに従います。'),
   ('06 · 消し方', 'アプリを消せば、消えます。', '端末に残すものは、Dual Wield Keyboard を端末から削除すると、すべて消えます。キーボードだけを止めるには、設定 → 一般 → キーボード → キーボード から外してください。私たちは、あなたのデータを何も持っていません。そのため、消去の申し出は要りません。'),
   ('07 · 変更と連絡先', '変えるときは、ここで知らせます。', 'このポリシーを変えるときは、このページを更新し、適用の日付を改めます。ご質問は contact@tengaira.com へ。')], ''),
]).replace('{DOT}', '。')

pri_en = sub_main([
 ('PRIVACY', 'PRIVACY POLICY · EFFECTIVE 2026-12-22', 'What you type<br>stays on your device',
  'This policy covers the data handled by Dual Wield Keyboard (the app and its keyboard). Dual Wield Keyboard is provided by Tengaira (Hideto Minegishi).',
  [('01 · DATA WE COLLECT', 'None.', 'Neither the app nor the keyboard uses the network. Nothing you type, no readings, no words you pick, and no usage records ever leave your device. There are no analytics or advertising tools.'),
   ('02 · FULL ACCESS', 'Never requested.', 'The keyboard works without “Allow Full Access”, so it cannot use the network.'),
   ('03 · CONVERSION', 'On your device only.', 'Japanese conversion runs on your device, using Mozc and the dictionary bundled with the app. Mozc itself doesn’t learn. The words you pick are remembered, with their readings, inside the keyboard only; they are never sent anywhere, and they aren’t remembered in password, email, URL, or number fields. You can erase them any time from the keyboard.'),
   ('04 · WHAT STAYS ON YOUR DEVICE', 'Settings, conversion learning, and game records.', 'Keyboard: the left/right swap, the typing style you chose for each side at each screen width (flick or QWERTY), the conversion settings files, and the conversion learning record (the words you picked, their readings of up to 20 characters, and how often and when you used them; up to 3,000 entries, dropped 180 days after last use, and excluded from backups). App: whether you finished the first-run guide, your best time in the typing game and its split times, and which stages you cleared. The conversion learning record contains the words you picked and their readings. None of the rest includes anything you typed.'),
   ('05 · THIRD PARTIES', 'Nothing is shared.', 'We don’t share any data with third parties. Purchases and payments happen on the App Store under Apple’s privacy policy.'),
   ('06 · DELETING YOUR DATA', 'Delete the app, and it’s gone.', 'Everything stored on your device is removed when you delete Dual Wield Keyboard. To stop using just the keyboard, remove it in Settings → General → Keyboard → Keyboards. We don’t hold any of your data, so there’s nothing to request for deletion.'),
   ('07 · CHANGES AND CONTACT', 'Changes are posted here.', 'If this policy changes, we’ll update this page and its effective date. Questions: contact@tengaira.com.')], ''),
]).replace('{DOT}', '.')

pages = {
 'index.ja.html': page('ja', 'Dual Wield Keyboard — 握ったまま、両手の親指で打つ。', 'AREA 00', '', ja_main, footer('ja'), 'index.html', 'EN'),
 'index.html':    page('en', 'Dual Wield Keyboard — Hold tight. Type with both thumbs.', 'AREA 00', '', en_main, footer('en'), 'index.ja.html', '日本語'),
 'support.ja.html': page('ja', 'サポート — Dual Wield Keyboard', 'SUPPORT', 'index.ja.html', sup_ja, footer('ja'), 'support.html', 'EN'),
 'support.html':    page('en', 'Support — Dual Wield Keyboard', 'SUPPORT', 'index.html', sup_en, footer('en'), 'support.ja.html', '日本語'),
 'privacy.ja.html': page('ja', 'プライバシーポリシー — Dual Wield Keyboard', 'PRIVACY', 'index.ja.html', pri_ja, footer('ja'), 'privacy.html', 'EN'),
 'privacy.html':    page('en', 'Privacy Policy — Dual Wield Keyboard', 'PRIVACY', 'index.html', pri_en, footer('en'), 'privacy.ja.html', '日本語'),
}
for name, s in pages.items():
    # トップの中の目次は同じページの中へ（"#feature" のまま）
    if name.startswith('index'):
        s = s.replace('href="#feature"', 'href="#feature"')
    for bad in ['モック', 'MOCK', 'xevious', 'sales']:
        assert bad not in s, (name, bad)
    open(os.path.join(dst, name), 'w', encoding='utf-8').write(s)
    print(name, len(s))
