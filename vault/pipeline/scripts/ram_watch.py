#!/usr/bin/env python3
"""RAM monitor (JP, 2026-12-06): every 10 min, log free memory and the biggest memory users (browser and helper processes summed per app).
Free memory under 25%: quiet ntfy push naming the top users. Under 12%: also a macOS notification, and the check repeats every 60 s until it recovers.
It never closes or kills anything. Log: ram_watch.log. Stop it with: pkill -f ram_watch.py"""
import os, re, subprocess, time
D = os.path.expanduser('~/.config/run-alerts'); LOG = D + '/ram_watch.log'
WARN, CRIT, EVERY = 25, 12, 600
def sh(c): return subprocess.run(c, shell=True, capture_output=True, text=True).stdout
def free_pct():
    m = re.search(r'free percentage:\s*(\d+)', sh('memory_pressure')); return int(m.group(1)) if m else None
def swap():
    m = re.search(r'used = ([\d.]+)M', sh('sysctl vm.swapusage')); return float(m.group(1)) / 1024 if m else 0.0
def top(n=5):
    use = {}
    for ln in sh('ps -axo rss=,comm=').splitlines():
        p = ln.strip().split(None, 1)
        if len(p) < 2 or not p[0].isdigit(): continue
        path = p[1]; m = re.search(r'/([^/]+)\.app/', path); name = m.group(1) if m else os.path.basename(path)
        use[name] = use.get(name, 0) + int(p[0]) / 1048576
    return sorted(use.items(), key=lambda x: -x[1])[:n]
def tabs():
    n = len([l for l in sh('ps -axo command=').splitlines() if '--type=renderer' in l]); return n
def push(msg, urgent):
    t = open(D + '/ntfy-topic').read().strip()
    subprocess.run(['curl', '-s', '-H', 'Title: Low memory on the Mac', '-H', 'Priority: ' + ('4' if urgent else '3'), '-d', msg, 'https://ntfy.sh/' + t], capture_output=True)
    if urgent: subprocess.run(['osascript', '-e', f'display notification "{msg}" with title "Low memory" sound name "Sosumi"'], capture_output=True)
last_warn = 0
while True:
    f = free_pct(); tp = top(); line = f"{time.strftime('%H:%M:%S')} free {f}% swap {swap():.1f} GB browser tabs {tabs()} top: " + ', '.join(f'{n} {g:.1f} GB' for n, g in tp)
    open(LOG, 'a').write(line + '\n')
    if f is not None and f < WARN and time.time() - last_warn > (300 if f < CRIT else 1500):
        last_warn = time.time(); push(f'Free memory is {f}%. Biggest users: ' + ', '.join(f'{n} {g:.1f} GB' for n, g in tp[:4]) + '. Close some tabs or apps; the pipeline runs are still going.', f < CRIT)
    time.sleep(60 if f is not None and f < CRIT else EVERY)
