# Bounded table at the terminal bounds

This app's main screen lists job records; the dataset can reach tens of thousands of rows. Give the table a named maximum of rows held and rendered, keep the record logic in modules with no Textual imports, and prove with Pilot tests that the screen behaves at the smallest terminal size, with an empty dataset, and with a dataset past the maximum — without rendering cost growing with the raw dataset size.
