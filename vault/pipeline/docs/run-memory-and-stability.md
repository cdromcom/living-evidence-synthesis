# Memory pressure during long pipeline runs: what happened, the monitor, and what to build next

Written 2026-12-06 by Claude with JP. For people who set up and run LIVES-DP (see `pipeline/SETUP.md` for setup). Status words: **verified** means checked in this session with a command; **not verified** means a belief or a guess.

## What happened

- The seven overnight runs of 2026-12-05 to 2026-12-06 (29 papers) were running on one 24 GB Mac (verified: `sysctl hw.memsize` reports 25,769,803,776 bytes).
- At about 06:33 the Claude Code session stopped a background watcher command with the message that the system was critically low on memory. This is verified from the notification text.
- JP reported that the computer froze overnight and the runs did not continue, and that about 4 hours were lost. The runs were at the content verification stop at 06:48 (verified from the notifier log) and JP resumed them after restarting and freeing RAM.
- JP's explanation is that background apps and browser tabs were left open and used the memory. **Not verified:** no memory log existed overnight, so the cause cannot be confirmed.
- Measured afterwards: the seven `lives_run.py` processes together used about 2.0 GB (verified with `ps`). On a 24 GB Mac the pipeline itself is small, so other applications are the likely cause. At 10:59 the largest users were Firefox 3.7 GB, Obsidian 1.6 GB, Python 1.4 GB, the Claude app 0.6 GB and Zulip 0.6 GB, with 82% of memory free and 10 browser tabs open.

## The fix: `pipeline/scripts/ram_watch.py`

A small background script (Python standard library only, macOS commands `memory_pressure`, `sysctl`, `ps`, `osascript`).

| Behavior | Detail |
|---|---|
| Sample interval | every 10 minutes (every 60 seconds while free memory is under 12%) |
| What it logs | `~/.config/run-alerts/ram_watch.log`: time, free memory percentage, swap used, number of browser tab processes, the five largest users (processes are added together per application, so Brave, Chrome and Firefox helpers count as one) |
| Warning | free memory under 25%: a quiet push to the ntfy topic named in `~/.config/run-alerts/ntfy-topic`, repeated at most every 25 minutes, naming the four largest users |
| Critical | free memory under 12%: a higher-priority push and a macOS notification with a sound, repeated at most every 5 minutes |
| What it never does | close, quit or kill anything |

Start it before any long run or batch set:

```
pgrep -f ram_watch.py || (nohup python3 pipeline/scripts/ram_watch.py < /dev/null >> ~/.config/run-alerts/ram_watch.out 2>&1 &)
```

Stop it with `pkill -f ram_watch.py`. Tested on 2026-12-06: one normal sample was logged. **Not verified:** the warning and critical alerts have not fired in a real low-memory event.

## Before starting a long run (human checklist)

1. Quit browsers or close tabs you do not need. Many tabs are the most likely memory use on the machine.
2. Quit other large applications (note-taking apps, chat apps, video calls).
3. Plug in the charger and set the Mac not to sleep (see the Amphetamine note in `SETUP.md` section 5 if you use it).
4. Start `ram_watch.py` and check that one process is running.
5. After a restart, nothing restarts the runs by itself. Resume each one with `python3 pipeline/scripts/lives_run.py --resume RUN_ID`.

## Limits of the monitor

- It warns; it cannot stop a freeze that happens between samples, or faster than a push reaches you.
- It stops if the Mac restarts or sleeps for long.
- The notifier that alerts at review stops (`~/.config/run-alerts/set_notify.py`) is a separate process and is silent about failed runs by JP's choice (2026-12-06); only `ram_watch.py` reports memory.

## Suggested next work (not built)

1. Have `lives_run.py` read free memory before submitting each stage and wait, or stop with a clear message, when it is under a set value, so a crowded machine pauses the run instead of freezing.
2. Cap the number of runs started at once on the same machine (seven ran in parallel here; the processes were small, but each one also holds the PDFs it uploads and the batch responses).
3. Record the peak memory of each run in the manifest so the next batch can be planned from measurements.
4. Add a Linux and Windows equivalent of the macOS calls in `ram_watch.py`.
5. Make the monitor start automatically with `batch_set.py start`.

## Related problems seen the same night (not memory)

These stopped runs without freezing the machine: a Gemini batch over 19 MB (fixed by splitting into batches of at most 17 MB in `lives_stages.py`), a Sonnet reply missing one closing brace (fixed by `loads_lenient` in `link_stance.py`), a network read error while downloading batch results (fixed by retries in `llm_batch.py`), and links to nodes removed at node review (fixed by `prune_dangling` in `link_auto.py`).
