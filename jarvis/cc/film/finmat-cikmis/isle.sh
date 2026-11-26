#!/bin/bash
# kullanım: bash isle.sh N -> media_bN/videos/bolum_N/720p30/bolum_N.mp4
N=$1
cd /c/sistem/sistem/jarvis/cc/film/finmat-cikmis
PYTHONIOENCODING=utf-8 /c/tools/manim-venv/Scripts/manim -qm --fps 30 --disable_caching --progress_bar none --media_dir media_b$N -o bolum_$N.mp4 bolum_$N.py Bolum$N > log-b$N.log 2>&1
F=media_b$N/videos/bolum_$N/720p30/bolum_$N.mp4
if [ -f $F ]; then echo "tamam $N $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F)"; else echo "HATA $N"; tail -25 log-b$N.log; fi
