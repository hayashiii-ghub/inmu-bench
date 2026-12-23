#!/bin/zsh
cd /private/tmp/claude-501/s/787324840394/scratchpad/pose; pids=(); for s in "$@"; do node calib.js $s > calib_$s.log 2>&1 & pids+=($!); done; for p in $pids; do wait $p; done; for s in "$@"; do cat calib_$s.log; done
