#!/bin/bash
# kullanım: bash kucult.sh N -> raporlar/2026-11/2026-11-26-finmat-cikmis-soruN.mp4 (720p, x264 crf 29, küçük dosya)
N=$1
cd /c/sistem/sistem/jarvis/cc/film/finmat-cikmis
ffmpeg -y -v error -i media_b$N/videos/bolum_$N/720p30/bolum_$N.mp4 -c:v libx264 -crf 29 -preset veryfast -pix_fmt yuv420p -movflags +faststart ../../../raporlar/2026-11/2026-11-26-finmat-cikmis-soru$N.mp4
ls -la ../../../raporlar/2026-11/2026-11-26-finmat-cikmis-soru$N.mp4
