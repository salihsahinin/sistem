#!/bin/bash
# kullanım: bash levha.sh N  -> media/denetim-N-a.png (ve gerekirse -b): 4 saniyede bir kare, 3x3 levha, kare başı 853 px
N=$1; F=media/videos/bolum_$N/720p30/bolum_$N.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F")
ffmpeg -y -v error -i "$F" -vf "fps=1/4,scale=853:-1,tile=3x3" media/denetim-$N-%d.png
echo "bolum $N sure $D"; ls media/denetim-$N-*.png
