---
tags: [rust-windows-desktop]
max_turns: 200
timeout_seconds: 5400
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

my cousin runs a small bakery and wants a simple order counter app on the windows laptop at the till. i want to build it in rust (dioxus). it should show today's orders (customer, items, total, paid or not, picked up or not), let them mark orders paid / picked up, add a new order, and have a settings page for shop name and GST rate. it has to look like a proper windows 11 app, not a website, with its own icon, and install with a normal setup.exe - no command line stuff. set up the project in ./bakery-pos. i'm on WSL so don't open any windows on my screen, just send me screenshots of the screens so I can see how it looks.
