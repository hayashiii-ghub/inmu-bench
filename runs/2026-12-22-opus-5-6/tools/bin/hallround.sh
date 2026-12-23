#!/bin/zsh
# 食堂の顔: 反映→撮影→広げる→（引数 fit なら当てはめ）
cd /private/tmp/claude-501/s/787324840394/scratchpad || exit 1
bin/mkver.sh "114 115 116" || exit 1; (cd shot && APP=$PWD/../ver/ node face5.mjs) || exit 1
N=(933 946 952 958 964 968 972 978 1006 1010 1015 1024); { (SZ=1914x1076 shot/fr.sh $N) & shot/facemap.sh $PWD/frames/map.json $N | tail -1; wait; }
uv run -q --with numpy --with pillow python -I bin/unwrap.py frames/g9.jpg 2:952,958,964,968 3:964,968,972,978 4:946,952,958,964,968,972 6:952,958,964 | cut -c1-120
[ "$1" = fit ] && { uv run -q --with numpy --with pillow python -I bin/feat2.py --chef | grep -v "^  " ; uv run -q --with numpy --with pillow python -I bin/feat2.py | grep -v "^  "; }
uv run -q --with pillow python -I bin/chef.py frames/g7.jpg 958 1015 1024; uv run -q --with pillow python -I bin/faces6.py frames/g6.jpg 1 958:1,2,3,4,6 1015:1,2,3,4,5,6 946:3,4 968:2,3,6 1024:5,6
