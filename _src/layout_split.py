"""Layout pass (Dec 2 2026): split long classless <p> blocks inside <main> into
short paragraphs at sentence ends. Adds whitespace only. No words change.
Run from the repo root: python3 _src/layout_split.py [--check]"""
import re, sys, glob, pathlib

ABBR = re.compile(r'(?:a\.m\.|p\.m\.|A\.M\.|P\.M\.|St\.|Ave\.|Mr\.|Mrs\.|Dr\.|U\.S\.|No\.|vs\.|etc\.|Sr\.|Jr\.|Sra\.|Sr\.|Dra\.)$')
MAX = 170  # characters of visible text per paragraph before we split

def sentences(html):
    out, start = [], 0
    for m in re.finditer(r'([.!?])(\s+)(?=[A-Z\u00bf\u00a1\u00c1\u00c9\u00cd\u00d3\u00da\u00d1])', html):
        # skip boundaries that sit inside a tag
        before = html[:m.start()+1]
        if before.rfind('<') > before.rfind('>'):
            continue
        if ABBR.search(before[-8:]):
            continue
        out.append(html[start:m.start()+1]); start = m.end()
    out.append(html[start:])
    return out

def vis(s): return len(re.sub(r'<[^>]+>', '', s))

def split_p(inner):
    if vis(inner) <= MAX:
        return None
    sents = sentences(inner)
    if len(sents) < 2:
        return None
    chunks, cur = [], ''
    for s in sents:
        if cur and vis(cur + ' ' + s) > MAX:
            chunks.append(cur); cur = s
        else:
            cur = (cur + ' ' + s) if cur else s
    chunks.append(cur)
    if len(chunks) < 2:
        return None
    # never leave an unbalanced tag in a chunk
    for c in chunks:
        if c.count('<a') != c.count('</a>') or c.count('<b>') != c.count('</b>'):
            return None
    return chunks

def process(html):
    a, b = html.find('<main'), html.find('</main>')
    if a < 0: return html
    main = html[a:b]
    def rep(m):
        ch = split_p(m.group(1))
        if not ch: return m.group(0)
        return '\n'.join('<p>%s</p>' % c for c in ch)
    main2 = re.sub(r'<p>(.*?)</p>', rep, main, flags=re.S)
    return html[:a] + main2 + html[b:]

if __name__ == '__main__':
    files = [f for f in glob.glob('**/*.html', recursive=True) if not f.startswith('_src')]
    changed = 0
    for f in files:
        h = pathlib.Path(f).read_text(encoding='utf-8')
        n = process(h)
        if n != h:
            changed += 1
            if '--check' not in sys.argv:
                pathlib.Path(f).write_text(n, encoding='utf-8')
    print('files changed:', changed)
