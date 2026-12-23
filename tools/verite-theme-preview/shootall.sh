#!/bin/sh
# usage: shootall.sh <html_dir> <out_dir>   (sequential: parallel full-page shots dropped image tiles)
for pg in home category product product-noir cart 404; do
  for w in 390 1440; do
    python3 "$(dirname "$0")/shoot.py" "$1/$pg-ar.html" "$2/$pg-$([ $w = 390 ] && echo mobile || echo desktop).png" $w
  done
done
