#!/bin/bash
# kullanım: bash levha2.sh N -> media/denetim2-N.png: 4.5 saniyede bir kare, 4x4 tek levha (düzeltme sonrası hızlı bakış)
N=$1; F=media/videos/bolum_$N/720p30/bolum_$N.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F")
ffmpeg -y -v error -ss 2 -i "$F" -vf "fps=1/4.5,scale=640:-1,tile=4x4" -frames:v 1 media/denetim2-$N.png
echo "bolum $N sure $D"
