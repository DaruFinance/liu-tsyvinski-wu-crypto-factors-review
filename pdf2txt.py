import sys, fitz
for f in sys.argv[1:]:
    d = fitz.open(f); t = '\n'.join('=== page %d\n' % (i + 1) + p.get_text() for i, p in enumerate(d))
    open(f[:-4] + '.txt', 'w').write(t); print(f, d.page_count, len(t))
