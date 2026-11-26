#!/bin/bash
# kullanım: bash birlestir.sh [ilk] [son] [cikti]  -> bölümleri sırayla tek dosyada birleştirir (yeniden kodlamadan)
# varsayılan: 00..22 -> C:\sistem\sistem\jarvis\raporlar\2026-11\2026-11-26-gva-film-v1.mp4
A=${1:-0}; B=${2:-22}; OUT=${3:-/c/sistem/sistem/jarvis/raporlar/2026-11/2026-11-26-gva-film-v1.mp4}
cd /c/sistem/sistem/jarvis/cc/film/gva-v1
: > birlesik-$A-$B.txt; EKSIK=""
for i in $(seq $A $B); do N=$(printf "%02d" $i); F=media_b$N/videos/bolum_$N/720p30/bolum_$N.mp4
  if [ -f $F ]; then echo "file '$F'" >> birlesik-$A-$B.txt; else EKSIK="$EKSIK $N"; fi; done
if [ -n "$EKSIK" ]; then echo "EKSIK bolumler:$EKSIK (birlestirme yapilmadi)"; exit 1; fi
ffmpeg -y -v error -f concat -safe 0 -i birlesik-$A-$B.txt -c copy "$OUT" && echo "tamam $OUT $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT") sn"
