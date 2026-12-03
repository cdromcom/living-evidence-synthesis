"""Offline tests for scripts/ai_tells_screen.py (JP, 2026-12-02): parse, category, tells_text and the prompt file. No model call, no network, no cost.
Run: python3 tests/test_ai_tells_screen.py   (from scripts/)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ai_tells_screen as A
bad = 0; n_ok = 0
def check(name, cond, detail=''):
    global bad, n_ok
    if cond: n_ok += 1
    else: bad += 1; print('MISMATCH', name, detail)

check('clean', A.parse('{"count": 2, "tells": ["stock words: \\"pivotal\\"", "closing line"]}') == {'count': 2, 'tells': ['stock words: "pivotal"', 'closing line']})
check('fenced', A.parse('```json\n{"count": 1, "tells": ["contrast frame"]}\n```') == {'count': 1, 'tells': ['contrast frame']})
check('trailing', A.parse('{"count": 0, "tells": []} Hope this helps.') == {'count': 0, 'tells': []})
check('leading', A.parse('Here: {"count": 1, "tells": ["x"]}') == {'count': 1, 'tells': ['x']})
check('garbage', A.parse('no json here') is None); check('empty', A.parse('') is None); check('broken', A.parse('{"count": 2, "tells": [') is None)
check('mismatch up', A.parse('{"count": 4, "tells": ["a", "b"]}')['count'] == 2)
check('mismatch down', A.parse('{"count": 0, "tells": ["a", "b"]}')['count'] == 2)
r = A.parse('{"count": 9, "tells": ["1","2","3","4","5","6","7","8","9"]}')
check('clamp 6', r['tells'] == ['1', '2', '3', '4', '5', '6'] and r['count'] == 6, r)
for c, want in [(0, 'None (0)'), (1, 'Low (1-2)'), (2, 'Low (1-2)'), (3, 'Medium (3-4)'), (4, 'Medium (3-4)'), (5, 'High (5+)'), (9, 'High (5+)')]: check(f'category {c}', A.category(c) == want, A.category(c))
check('category no abstract', A.category(0, has_abstract=False) == 'No abstract')
check('tells_text 0', A.tells_text(0, []) == ''); check('tells_text 2', A.tells_text(2, ['a', 'b']) == '2: a; b')
S = A.load_system()
check('prompt loads', 'Count each DISTINCT tell type' in S and '## Notes' not in S and 'pilot' not in S)
for k in range(1, 9): check(f'tell type {k}', f'\n{k}. ' in S)
check('prompt json format', '{"count": <int>, "tells": [..]}' in S)
print('ok', n_ok, 'bad', bad); sys.exit(1 if bad else 0)
