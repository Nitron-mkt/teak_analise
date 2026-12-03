"""Monta politica.html a partir de capa.part + secoes.part, com uma distribuicao de paginas."""
import io, re, json, sys, os

D = os.path.dirname(os.path.abspath(__file__))
KMARK = ('<svg class="kmark" viewBox="0 0 112 150" aria-hidden="true">'
         '<rect x="0" y="0" width="20" height="150" fill="currentColor"/>'
         '<path d="M28 116 L92 30 L112 30 L48 116 Z" fill="#D2A044"/>'
         '<path d="M42 98 L112 150 L84 150 L28 112 Z" fill="#1F8A5F"/>'
         '</svg>')

HEAD = ('<div class="rh"><div class="mark">Tea' + KMARK + 'Brazil</div>'
        '<div class="tag">Política comercial · Representantes</div></div>')


def foot(n):
    return ('<div class="rf"><span>Teak Brazil · Política comercial 2026</span>'
            '<span class="pg">%d</span></div>' % n)


def montar(dist=None):
    capa = io.open(os.path.join(D, 'capa.part'), encoding='utf-8').read()
    secs = re.findall(r'<section>.*?</section>',
                      io.open(os.path.join(D, 'secoes.part'), encoding='utf-8').read(),
                      flags=re.S)
    if dist is None:
        dist = [[i] for i in range(1, len(secs) + 1)]
    out = [capa]
    for i, grp in enumerate(dist, start=2):
        chunk = '\n'.join(secs[j - 1] for j in grp)
        out.append('\n<!-- PÁGINA %d -->\n<div class="page">\n%s\n%s\n%s\n</div>\n'
                   % (i, HEAD, chunk, foot(i)))
    out.append('\n</body>\n</html>\n')
    io.open(os.path.join(D, 'politica.html'), 'w', encoding='utf-8').write(''.join(out))
    return len(secs)


if __name__ == '__main__':
    dist = json.loads(sys.argv[1]) if len(sys.argv) > 1 else None
    n = montar(dist)
    print('seções:', n, '| páginas:', (len(dist) + 1) if dist else n + 1)
