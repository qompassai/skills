# Loot roller notes

LootRoller.roll_table(table: Array) -> Array picks entries by weight. Currently uses randf() / randi() directly. Replay tests record inputs and expect identical loot; they diverge. A tester reported a wrong drop and noted 'seed 4213' from the debug overlay, but nothing in the code accepts a seed today. Notes say nothing about how live runs should choose their seed.
