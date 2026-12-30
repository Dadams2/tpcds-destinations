#!/bin/bash
# The grid: 5 profiles x 2 arms x 3 goal shares = 30 cells, one per line: PROFILE ARM SHARE.
# Long cells (ESW, step cap 157) first.
for p in esw rda sqlshare react_ida trivago; do for share in 0.75 0.5 0.25; do for arm in shallow-2 shallow-1; do
  echo "$p $arm $share"
done; done; done
