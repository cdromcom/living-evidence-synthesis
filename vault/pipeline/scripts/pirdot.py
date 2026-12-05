"""PIRD-OT slot names shared by the verifier, the node writer and the sheet writer (JP, 2026-12-04). P, I, R, D, T are strings on a finding; O (Outcome) is the list `metrics`."""
SLOTS = {'P': 'Population', 'I': 'Index test', 'R': 'Reference test', 'D': 'Diagnosis of interest', 'O': 'Outcome', 'T': 'Timeframe'}
FIELDS = ('P', 'I', 'R', 'D', 'T', 'context', 'metrics')   # replaces ('P', 'I', 'C', 'O', 'S', 'T')

def metrics_text(f):
    """The Outcome of a finding as one line per metric: 'accuracy: F1 = 0.71 proportion (PDF page 5)'. Empty list gives 'Not reported'."""
    ms = f.get('metrics') or []
    return '; '.join(f"{m.get('outcome', '')}: {m.get('measure', '')} = {m.get('value', '')} {m.get('unit', '')} (PDF page {m.get('pdf_page', '')})".replace('  ', ' ') for m in ms) or 'Not reported'

def slot_text(f, k):
    """Text of slot k of finding f; O is built from the metrics list."""
    return metrics_text(f) if k == 'O' else (f.get(k) or 'Not reported')
