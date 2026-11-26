#!/bin/bash
# kullanım: bash levha.sh NN [baslangic_sn] -> levha/bNN-<baslangic>.png: 3 saniyede bir kare, 5x5 levha (75 sn kapsar)
N=$1; SS=${2:-1}
cd /c/sistem/sistem/jarvis/cc/film/gva-v1 && mkdir -p levha
F=media_b$N/videos/bolum_$N/720p30/bolum_$N.mp4
ffmpeg -y -v error -ss $SS -i "$F" -vf "fps=1/3,scale=640:-1,tile=5x5" -frames:v 1 levha/b$N-$SS.png && echo "levha/b$N-$SS.png"
