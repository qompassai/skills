# Spawn log excerpt (sparse trail, driver moving +x at constant speed)

frame 101: driver x=1.000 | wrote pos slot 7 (x=0.970), life slot 6
frame 102: driver x=1.030 | wrote pos slot 8 (x=1.000), life slot 7
frame 103: driver x=1.060 | wrote pos slot 9 (x=1.030), life slot 8
frame 104: driver x=1.090 | wrote pos slot 10 (x=1.060), life slot 9

Observations: every mote's position lands in the slot AFTER the
slot that received its life value; each mote renders where the
previous mote started. Spacing between spawns is a steady 0.030
and no frame spawns more than 14 motes. Dense trails mask the
symptom; this sparse one shows it on every spawn.
