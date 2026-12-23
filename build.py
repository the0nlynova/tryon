# Builds dist/try-on-mirror.html: the page source with the built-in shirt data inlined.
import pathlib
root = pathlib.Path(__file__).parent
s = (root / 'src/try-on-mirror.src.html').read_text()
d = (root / 'src/shirt_data.js').read_text()
assert '/*SHIRT_DATA*/' in s
(root / 'dist/try-on-mirror.html').write_text(s.replace('/*SHIRT_DATA*/', d))
print('wrote dist/try-on-mirror.html')
