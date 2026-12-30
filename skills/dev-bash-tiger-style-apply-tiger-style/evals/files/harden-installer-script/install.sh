#!/bin/bash
DEST=$1
TMP=/tmp/install-work
mkdir $TMP
cd $TMP
for f in $(ls *.pkg); do
  cp $f $DEST/
done
echo installed $DEST
