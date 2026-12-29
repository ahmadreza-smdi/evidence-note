"""Build the portable Evidence Note exercise from local files, Python 3.10+."""
from base64 import b64encode
from hashlib import sha256
import json
import sys
import audit

HERE = audit.HERE
OUTPUT = 'Samadi-AI-Citation-Audit.html'
SOURCE = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_e_aits?format=JSON&lang=EN'
META = 'https://ec.europa.eu/eurostat/cache/metadata/en/isoc_e_esms.htm'
SITE = 'https://a-samadi.com/'


def read(name):
    return (HERE / name).read_text(encoding='utf-8')


def signature(s):
    return "'sha256-" + b64encode(sha256(s.encode()).digest()).decode() + "'"


def build():
    rows = list(audit.comparisons((HERE / 'observations.csv').read_bytes()))
    audit.require(audit.export(rows) == (HERE / 'audit.csv').read_bytes(), 'Recheck audit.csv')
    old, new = audit.totals(rows)
    audit.require((old['countries'], old['three'], old['different'], old['sensitive']) == (25, 3, 21, 4)
                  and (new['countries'], new['three'], new['different'], new['sensitive']) == (25, 11, 21, 0),
                  'Recheck the comparison')
    words = json.loads(read('words.json'))
    urls = {k: SITE + ('' if k == 'en' else k + '/') + 'tools/ai-use-by-firm-size/' for k in words}
    payload = json.dumps(dict(words=words, data=rows, web=urls, source=SOURCE),
                         ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    css, js = read('audit.css'), read('audit.js')
    audit.require('</script' not in js and '</style' not in css, 'Check embedded content')
    policy = (f"default-src 'none'; script-src {signature(js)} {signature(payload)}; "
              f"style-src {signature(css)}; base-uri 'none'; form-action 'none'")

    def label(k):
        return f'<span data-copy="{k}"></span>'

    choices = ''.join(f'<button id="choice{i}" aria-pressed="false"><span id="label{i}"></span>'
                      f'<bdi dir="ltr">{v}</bdi></button>' for i, v in enumerate(['10–49', '50–249', '250+']))
    metrics = ''.join(f'<button id="metric{i}" aria-pressed="false"></button>' for i in range(3))
    return f"""<!doctype html>
<html lang="en" dir="ltr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="author" content="Ahmadreza Samadi"><meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="{policy}">
<title>Who leads in AI adoption? | Ahmadreza Samadi</title><style>{css}</style></head>
<body><header><div lang="en" dir="ltr"><b>Ahmadreza Samadi</b><span>Evidence Note · 01 / Eurostat</span></div>
<select id="lang" aria-label="Language · زبان · اللغة">
<option value="en" lang="en">English</option><option value="fa" lang="fa">فارسی</option><option value="ar" lang="ar">العربية</option></select></header>
<noscript>Read audit.csv for all 50 comparisons. فایل audit.csv را باز کنید. افتح ملف audit.csv.</noscript>
<main id="app" hidden>
<h1 data-copy="title"></h1><p id="intro" data-copy="intro"></p>
<div class="filters"><label>{label('geo')}<select id="geo"></select></label>
<label>{label('time')}<select id="time" dir="ltr"><option value="2025">2024–2025</option><option value="2026" selected>2025–2026</option></select></label></div>
<fieldset><legend data-copy="pick"></legend><div class="choices metrics">{metrics}</div></fieldset>
<p id="formula" aria-live="polite"></p>
<table><caption id="caption"></caption>
<thead><tr><th scope="col" data-copy="sizes"></th><th scope="col" id="start" dir="ltr"></th>
<th scope="col" id="end" dir="ltr"></th><th scope="col" id="gain"></th><th scope="col" id="relative"></th></tr></thead>
<tbody id="cells"></tbody></table>
<p id="help" data-copy="help" hidden></p>
<fieldset><legend data-copy="guess"></legend><div class="choices">{choices}</div></fieldset>
<p id="unit" data-copy="unit"></p>
<div aria-live="polite" aria-atomic="true"><div id="feedback" hidden>
<strong id="answer"></strong><p id="best"></p><p id="weak" data-copy="weak" hidden></p></div></div>
<button id="download" data-copy="download" hidden></button><p id="use" data-copy="use" hidden></p>
<p id="finding" data-copy="finding"></p>
<details><summary data-copy="how"></summary><p data-copy="limit"></p><p data-copy="method"></p></details>
<footer><p data-copy="credit"></p><p lang="en" dir="ltr">Data © European Union, Eurostat · isoc_e_aits · 15 Dec 2026</p>
<nav class="line"><a href="{SOURCE.replace('&', '&amp;')}" data-copy="data"></a>
<a href="{META}" data-copy="notes"></a><a id="site" data-copy="site"></a></nav></footer>
</main><script type="application/json" id="study">{payload}</script><script>{js}</script></body></html>
"""


if __name__ == '__main__':
    data = build().encode('utf-8')
    if sys.argv[1:] == ['--check']:
        audit.require(data == (HERE / OUTPUT).read_bytes(), 'Rebuild HTML')
    else:
        audit.require(not sys.argv[1:], 'Use --check or no arguments')
        (HERE / OUTPUT).write_bytes(data)
