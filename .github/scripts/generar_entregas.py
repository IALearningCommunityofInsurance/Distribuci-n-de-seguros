"""Regenera pulso/entregas.json a partir de articulos/*_actualidad-*.html.
Una entrega que no se pueda leer (no tiene 6 noticias, falta el nº...) se omite y se avisa,
sin romper el resto."""
import re, glob, json, html, os, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
t = lambda x: html.unescape(re.sub('<[^>]+>', '', x)).strip()
salida = []
for f in sorted(glob.glob(os.path.join(RAIZ, 'articulos', '*_actualidad-*.html')), reverse=True):
    nombre = os.path.basename(f)
    try:
        s = re.sub(r'<style.*?</style>', '', open(f, encoding='utf8').read(), flags=re.S)
        g = lambda p: t(re.search(p, s, re.S).group(1))
        wk = g(r'ii-week">(.*?)</p>')
        e = dict(n=int(re.search(r'nº\s*(\d+)', wk).group(1)), semana=wk.split(' ·')[0], fecha=nombre[:10],
                 url='/articulos/' + nombre, titulo=g(r'<h1[^>]*>(.*?)</h1>'), lead=g(r'ii-lead">(.*?)</p>'),
                 cierre=re.sub(r'^Pregunta abierta\.\s*', '', g(r'ii-close"><p>(.*?)</p>')), noticias=[])
        for b in s.split('class="ii-item"')[1:]:
            m = re.search(r'ii-meta"><span class="ii-tag">(.*?)</span>(.*?)·\s*<a[^>]*href="(.*?)"', b, re.S)
            e['noticias'].append(dict(t=t(re.search(r'<h2>(.*?)</h2>', b, re.S).group(1)),
                                      p=t(re.search(r'</h2>\s*<p>(.*?)</p>', b, re.S).group(1)),
                                      dato=t(m[1]), fuente=t(m[2]).rstrip(' ·').strip(), url=html.unescape(m[3])))
        if len(e['noticias']) != 6:
            raise ValueError('tiene %d noticias, no 6' % len(e['noticias']))
        salida.append(e)
    except Exception as err:
        print('AVISO: se omite', nombre, '->', err, file=sys.stderr)
if not salida:
    sys.exit('Ninguna entrega legible: no se toca entregas.json')
salida.sort(key=lambda e: -e['n'])
destino = os.path.join(RAIZ, 'pulso', 'entregas.json')
nuevo = json.dumps(salida, ensure_ascii=False, indent=1)
if not os.path.exists(destino) or open(destino, encoding='utf8').read() != nuevo:
    open(destino, 'w', encoding='utf8').write(nuevo)
print([(e['n'], e['fecha']) for e in salida])
