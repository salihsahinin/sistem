#!/bin/bash
# kullanım: bash son-isle.sh N  -> media_son2/bN/videos/bolum_N/1080p30/bolum_N.mp4 (1920x1080, 30 kare/sn)
N=$1
cd /c/sistem/sistem/jarvis/cc/film/finmat-v1
PYTHONIOENCODING=utf-8 /c/tools/manim-venv/Scripts/manim -r 1920,1080 --fps 30 --disable_caching --progress_bar none --media_dir media_son2/b$N -o bolum_$N.mp4 bolum_$N.py Bolum$N > media_son2/log-b$N.log 2>&1
if [ -f media_son2/b$N/videos/bolum_$N/1080p30/bolum_$N.mp4 ]; then echo "tamam $N $(ffprobe -v error -show_entries format=duration -of csv=p=0 media_son2/b$N/videos/bolum_$N/1080p30/bolum_$N.mp4)"; else echo "HATA $N"; tail -5 media_son2/log-b$N.log; fi
