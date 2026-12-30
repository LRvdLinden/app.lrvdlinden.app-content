#!/bin/bash
# gif.sh <map met mp4's> [fps] [breedte] [lossy]: maakt van beide films een GIF
U=$1; F=${2:-15}; B=${3:-540}; V=${4:-20}; T=$(mktemp -d); D=$(dirname "$0")
for v in nu appstore; do
 S="fps=$F,scale=$B:-1:flags=lanczos"
 ffmpeg -y -v error -i $U/laadvrij-uitleg-$v.mp4 -vf "$S,palettegen=max_colors=216:reserve_transparent=0" $T/p.png; python3 $D/palet.py $T/p.png $T/q.png
 ffmpeg -y -v error -i $U/laadvrij-uitleg-$v.mp4 -i $T/q.png -lavfi "$S[b];[b][1:v]paletteuse=dither=none:diff_mode=rectangle" -loop 0 $T/r.gif
 gifsicle -O3 --lossy=$V $T/r.gif -o $U/laadvrij-uitleg-$v.gif
done; rm -r $T
