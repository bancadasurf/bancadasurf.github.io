"""Desenha og/*.jpg, a imagem que aparece quando alguém manda o link. Precisa do Playwright."""
import json,pathlib
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent
H='''<style>@font-face{font-family:H;src:url(fonte.woff2);font-weight:100 900}body{margin:0;width:1200px;height:630px;background:#14343d;color:#fff;font-family:H;position:relative;overflow:hidden}svg{position:absolute;inset:0}.c{position:absolute;left:72px;top:60px;right:72px}.l{display:flex;gap:18px;align-items:center;font-size:42px;font-weight:700}h1{font-size:84px;line-height:1.05;letter-spacing:-.02em;margin:52px 0 20px;max-width:900px;text-wrap:balance}p{font-size:40px;margin:0;color:#ffcf91;font-weight:600}b{position:absolute;left:72px;bottom:34px;font-size:40px}</style>
<svg viewBox="0 0 1200 630"><circle cx="1040" cy="150" r="82" fill="#ffb454"/><path fill="#1f4f59" d="M0 500q150-50 300 0t300 0 300 0 300 0V630H0z"/><path fill="#2f6f77" d="M0 550q130-46 260 0t260 0 260 0 260 0 260 0V630H0z"/></svg><div class="c"><div class="l"><img src="img/onda-180.png" width="68" height="68" style="border-radius:16px">Bancada</div><h1>%s</h1><p>%s</p></div><b>bancadasurf.com.br</b>'''
with sync_playwright() as pw:
    g=pw.chromium.launch().new_page(viewport={'width':1200,'height':630})
    g.route('https://x.test/**',lambda r:r.fulfill(body='<!DOCTYPE html><html></html>',content_type='text/html') if r.request.url.endswith('.test/') else r.fulfill(path=R/r.request.url.split('.test/')[1]));g.goto('https://x.test/')
    for n,t,p in json.loads((R/'ferramentas/cartoes.json').read_text(encoding='utf-8')):
        g.set_content(H%(t,p));g.evaluate('document.fonts.ready');g.wait_for_timeout(120);g.screenshot(path=str(R/f'og/{n}.jpg'),type='jpeg',quality=82)
