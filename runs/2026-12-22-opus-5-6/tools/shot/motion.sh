#!/bin/zsh
# 食堂を4コマおきに撮って残す: motion.sh [コマ…] → frames/mo_<コマ>.jpg
cd /private/tmp/claude-501/s/787324840394/scratchpad/shot; fr=(${@:-933 937 941 945 949 953 957 961 965 969 973 977 981 985 989 993 997 1001 1005 1009 1013 1017 1021 1027}); [[ ${#fr} == 1 ]] && fr=(${(s: :)fr}); n=${#fr}; k=$(( (n+2)/3 ))
part() { local id=$1; shift; local ts=(); for f in $@; do ts+=($(python3 -c "print(round(($f-1)/30,4))")); done; node shoot.mjs mo_$id 1914x1076 $ts | grep -v 画面; local i=0; for f in $@; do mv mo_$id/$(printf %03d $i).jpg ../frames/mo_$f.jpg; i=$((i+1)); done; rm -rf mo_$id; }
part a ${fr[1,$k]} & part b ${fr[$((k+1)),$((2*k))]} & [[ $n -gt $((2*k)) ]] && part c ${fr[$((2*k+1)),$n]} & wait
