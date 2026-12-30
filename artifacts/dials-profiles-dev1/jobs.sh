#!/bin/bash
# The grid: 2 profiles x 2 arms x 9 settings = 36 cells, one per line: PROFILE ARM NAME [dial flags...].
# Settings: off; goal switching gamma {0.25, 0.65, 1} unrelated and 0.25 related; the four stop rules at
# literature values (DIALS.md). Long cells first (ESW's cutoff explores 51 of its 157 steps).
while read -r name flags; do
  for p in esw sqlshare; do for arm in shallow-2 shallow-1; do echo "$p $arm $name $flags" | sed 's/ $//'; done; done
done <<'SETTINGS'
litcutoff --process-stop cutoff --process-stop-params c=0.325
g1u --process-gamma 1 --process-switch-goal unrelated
g0.65u --process-gamma 0.65 --process-switch-goal unrelated
g0.25u --process-gamma 0.25 --process-switch-goal unrelated
g0.25r --process-gamma 0.25 --process-switch-goal related
off
litaspiration --process-stop aspiration --process-stop-params a0=0.8,delta=0.018
litfrustration --process-stop frustration --process-stop-params k=5
litmvt --process-stop mvt --process-stop-params w=3
SETTINGS
