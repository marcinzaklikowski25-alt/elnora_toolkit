from pathlib import Path
p = Path('gui.py')
text = p.read_text('utf-8')
start = text.index('self.nav_buttons_data')
end = text.index('self.build_navigation_buttons', start)
chunk = text[start:end]
print(repr(chunk))
print('\n---lines---')
for i, line in enumerate(chunk.splitlines(), 1):
    print(f'{i}: {repr(line)}')
