#!/bin/bash
# kullanım: bash levha3.sh N [baslangic_sn] -> media/v2-N.png: 3 saniyede bir kare, 5x5 levha (anlatım v2 denetimi)
N=$1; SS=${2:-1}; F=media/videos/bolum_$N/720p30/bolum_$N.mp4
ffmpeg -y -v error -ss $SS -i "$F" -vf "fps=1/3,scale=640:-1,tile=5x5" -frames:v 1 media/v2-$N.png
echo "bolum $N sure $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F) anlat=$(grep -c 'anlat(' bolum_$N.py)"
