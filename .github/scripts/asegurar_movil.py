"""Garantiza que todo artículo del hub enlaza /movil.css (adaptación a móvil) y declara viewport.
Idempotente: si la página ya lo lleva, no la toca. Imprime los archivos modificados."""
import glob
LINK = '<link rel="stylesheet" href="/movil.css">'
META = '<meta name="viewport" content="width=device-width, initial-scale=1">'
for f in sorted(glob.glob('articulos/*.html')):
    s = open(f, encoding='utf8').read()
    o = s
    if 'movil.css' not in s:
        if '</head>' in s:
            s = s.replace('</head>', LINK + '\n</head>', 1)
        else:  # fragmento sin <head> (Elementor/WordPress): al final
            s = s.rstrip('\n') + '\n' + LINK + '\n'
    if 'name="viewport"' not in s:
        s = s.replace('</head>', META + '\n</head>', 1) if '</head>' in s else META + '\n' + s
    if s != o:
        open(f, 'w', encoding='utf8').write(s)
        print('actualizado', f)

# Enlaces HTML a otros artículos en cada página (véase enlaces_relacionados.py)
import runpy, os
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'enlaces_relacionados.py'))
