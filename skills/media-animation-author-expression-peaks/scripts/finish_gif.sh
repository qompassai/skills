#!/bin/bash
# finish_gif.sh <joined.mp4> <out_stem> : grid+palette finish per RECORD.md S4
set -eu
cd "$(dirname "$0")/.."
JOINED="$1"; STEM="$2"
ffmpeg -y -loglevel error -i "$JOINED" -vf "fps=12,scale=128:192:flags=neighbor" work/grid2.tmp.mp4
ffmpeg -y -loglevel error -i work/grid2.tmp.mp4 -vf "palettegen=max_colors=192" work/palette2.png
ffmpeg -y -loglevel error -i work/grid2.tmp.mp4 -i work/palette2.png \
  -lavfi "paletteuse=dither=none,scale=384:576:flags=neighbor" -loop 0 "work/$STEM.tmp.gif"
ffmpeg -y -loglevel error -i work/grid2.tmp.mp4 -i work/palette2.png \
  -lavfi "paletteuse=dither=none,scale=512:768:flags=neighbor" \
  -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart "work/$STEM.tmp.mp4"
echo "finished $STEM"
