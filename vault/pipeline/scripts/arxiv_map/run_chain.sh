#!/bin/zsh
# Runs the arXiv map steps in order, one model at a time (JP 2026-12-11). Times go to timing.log.
O=~/.cache/lives-bench/arxiv_map; S=~/living-synthesis/pipeline/scripts/arxiv_map; P=~/.cache/lives-bench/venv-embed/bin/python; SNAP=~/living-synthesis/pipeline/screening/arxiv-metadata-oai-snapshot.json
cd $O
until grep -q '^done' static.log; do sleep 10; done; echo "static embed end $(date +%H:%M:%S)" >> timing.log
step() { echo "$1 start $(date +%H:%M:%S)" >> timing.log; shift; "$@" || { echo "FAILED $(date +%H:%M:%S): $*" >> timing.log; exit 1; }; echo "end $(date +%H:%M:%S)" >> timing.log; }
step bm25 $P -u $S/bm25_seed_scores.py $SNAP $O > bm25.log 2>&1
step stage1 $P -u $S/stage1.py $O > stage1.log 2>&1
step yuan $P -u $S/embed_pool.py $O yuan > yuan.log 2>&1
step specter2 $P -u $S/embed_pool.py $O specter2 > specter2.log 2>&1
echo "chain done $(date +%H:%M:%S)" >> timing.log
