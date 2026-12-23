#!/bin/zsh
# 1人の顔をいくつかの向きから: heads.sh out.jpg 人 [EXの配列]
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; d=h_$$; URL_="file://$PWD/face.html" PRE="${3:+EX=$3}" node shoot.mjs $d 720x720 "b0@$2,0,0,1.1,16" "b0@$2,40,0,1.1,16" "b0@$2,88,0,1.1,16"
/usr/bin/python3 - $d $1 <<'P'
import sys; from PIL import Image
d,o=sys.argv[1:]; sh=Image.new('RGB',(1950,650))
for i in range(3): sh.paste(Image.open(f'{d}/{i:03d}.jpg').resize((650,650),Image.LANCZOS),(i*650,0))
sh.save(o,quality=90)
P
rm -rf $d
