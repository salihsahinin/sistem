#!/bin/bash
# kullanım: bash isle.sh NN  (iki haneli, ör. 07) -> media_bNN/videos/bolum_NN/720p30/bolum_NN.mp4 (1280x720, 30 kare/sn)
N=$1; S=$((10#$N))
cd /c/sistem/sistem/jarvis/cc/film/gva-v1
PYTHONIOENCODING=utf-8 /c/tools/manim-venv/Scripts/manim -qm --fps 30 --disable_caching --progress_bar none --media_dir media_b$N -o bolum_$N.mp4 bolum_$N.py Bolum$S > log-b$N.log 2>&1
F=media_b$N/videos/bolum_$N/720p30/bolum_$N.mp4
if [ -f $F ]; then echo "tamam $N $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F) sn anlat=$(grep -c 'anlat(' bolum_$N.py)"; else echo "HATA $N"; tail -25 log-b$N.log; fi
