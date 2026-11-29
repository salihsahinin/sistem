#!/bin/bash
# kullanım: bash isle.sh 01 a [kalite: l | m]  ->  media_b01a/videos/bolum_01/<çözünürlük>/bolum_01a.mp4
N=$1
P=$2
K=${3:-m}
cd /c/sistem/sistem/jarvis/cc/film/rl-kisa
PYTHONIOENCODING=utf-8 /c/tools/manim-venv/Scripts/manim -q$K --fps 30 --disable_caching --progress_bar none --media_dir media_b$N$P -o bolum_$N$P.mp4 bolum_$N.py Bolum$N$P > log-b$N$P.log 2>&1
F=$(ls media_b$N$P/videos/bolum_$N/*/bolum_$N$P.mp4 2>/dev/null | tail -1)
if [ -n "$F" ]; then echo "tamam $N$P $F $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F)"; else echo "hata $N$P"; tail -25 log-b$N$P.log; fi
