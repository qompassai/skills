# MV event-command map (interpreter surface)

Measured on Exploited Innocence (81,540 commands, 59 maps + 4 common
events). Counts are that title's; the code semantics are MV-general.

| Code | Meaning | Count | Interpreter treatment |
|---|---|---|---|
| 101/401 | Show Text / text line | 15,955 / 21,600 | render block, advance on input |
| 102/402/403/404 | Choices / when / cancel / end | 309 / 708 / — / 309 | prompt, branch by marker scan |
| 105/405 | Scrolling text / line | 3 / 29 | render block, advance on input |
| 108/408 | Comment / continuation | 693 / 162 | no-op |
| 111/411/412 | Conditional / Else / End | 2,391 / 66 / 2,391 | indent-matched skip both ways |
| 112/113/413 | Loop / Break / Repeat | 7 / 7 / 7 | loop-back scan; break skips past 413 |
| 115 | Exit Event Processing | 773 | unwind the call stack |
| 117 | Common Event | — | push frame (call stack) |
| 118/119 | Label / Jump to Label | 34 / 63 | scan current list |
| 121/122/123 | Switches / Variables / Self-Switch | 1,130 / 2,211 / 30 | MV operand semantics |
| 125/126/127/128 | Gold / Item / Weapon / Armor | 176 / — | gold + item set (weapons/armor counted) |
| 201 | Transfer Player | 708 | change map, run autorun pages |
| 205/505 | Move Route / route step | 848 / 2,513 | counted, not simulated |
| 221/222 | FadeOut / FadeIn | 4,198 / 4,053 | presentation no-op (timing in 230) |
| 230 | Wait | 8,319 | frame count recorded |
| 231/235 | Show / Erase Picture | 4,848 / 2,008 | resolve vs decrypted assets, count |
| 241/242/245/250 | BGM / BGS / ME / SE | 3 / 3 / — / 135 | named in transcript |
| 322 | Change Actor Images | 32 | counted |
| 352/354 | Save screen / Game Over | 6 / 5 | counted |
| 355/655/356 | Script / script line / plugin | 87 / 34 / 1 | counted in stats.script_calls |

Page triggers: 0 action, 1 player touch, 2 event touch, 3 autorun,
4 parallel. Autorun runs on map entry; parallel common events with
trigger 2 run when their switch is on.
