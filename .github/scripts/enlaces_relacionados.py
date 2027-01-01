"""Escribe en cada artículo un bloque «Seguir leyendo» con enlaces HTML a la biblioteca y a 3 artículos.
Los buscadores ven así los enlaces sin ejecutar JavaScript. El catálogo es el de ii-nav.js, con su misma
regla de relacionados; al abrir la página, ii-nav.js sustituye este bloque por el suyo.
Idempotente: se puede ejecutar tantas veces como se quiera. Imprime los archivos modificados."""
import glob, html, os, re
INI, FIN = '<!-- ii-relacionados -->', '<!-- /ii-relacionados -->'
js = open('ii-nav.js', encoding='utf8').read()
CAT = []
for m in re.finditer(r"\{\s*f:\s*'([^']+)',\s*t:\s*'((?:[^'\\]|\\.)*)',\s*c:\s*(\[[^\]]*\]|\d+)", js):
    CAT.append((m[1], re.sub(r"\\(.)", r"\1", m[2]), [int(x) for x in re.findall(r'\d+', m[3])]))
CSS = ('<style>#iinav-more.ii-rel{box-sizing:border-box;max-width:900px;margin:48px auto;padding:22px 24px;background:#fff;'
       'border-top:3px solid #E4382E;font:16px/1.5 Inter,Arial,sans-serif;color:#262626}'
       '#iinav-more.ii-rel h2{font:700 22px/1.25 Lora,Georgia,serif;color:#262626;margin:0 0 10px;padding:0;border:0}'
       '#iinav-more.ii-rel ul{margin:0 0 12px;padding:0 0 0 20px}#iinav-more.ii-rel li{margin:6px 0}'
       '#iinav-more.ii-rel a{color:#C92F26}#iinav-more.ii-rel p{margin:0}</style>')

def relacionados(i):
    rel, n = [], len(CAT)
    for area in CAT[i][2]:
        for k in range(1, n):
            a = CAT[(i + k) % n]
            if len(rel) < 3 and a not in rel and area in a[2]: rel.append(a)
    for k in range(1, n):
        a = CAT[(i + k) % n]
        if len(rel) < 3 and a not in rel: rel.append(a)
    return rel

for i, (f, _, _) in enumerate(CAT):
    ruta = 'articulos/' + f
    if not os.path.exists(ruta): continue
    o = open(ruta, encoding='utf8', newline='').read()
    s = re.sub(re.escape(INI) + r'.*?' + re.escape(FIN) + r'\n?', '', o, flags=re.S)
    lis = ''.join('<li><a href="/articulos/%s">%s</a></li>' % (a[0], html.escape(a[1])) for a in relacionados(i))
    b = ('%s%s<section id="iinav-more" class="ii-rel" aria-label="Seguir leyendo"><h2>Seguir leyendo</h2><ul>%s</ul>'
         '<p><a href="/">Volver a la biblioteca de Insur·Insights</a></p></section>%s\n') % (INI, CSS, lis, FIN)
    # antes del último pie de página; si no hay, antes del cierre o al final
    p = s.rfind('<footer')
    if p < 0: p = s.rfind('<!-- ii-nav -->')
    if p < 0: p = s.rfind('</body>')
    if p < 0: p = s.rfind('<link rel="stylesheet" href="/movil.css">')
    if p < 0: p = len(s)
    s = s[:p] + b + s[p:]
    if s != o:
        open(ruta, 'w', encoding='utf8', newline='').write(s)
        print('enlaces', ruta)
