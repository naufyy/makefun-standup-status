import os

# One 160-character standup status line, written verbatim to /output/entry.txt.
# The line reports shipped work, current work and the blocker in the agent's
# own voice, with specific numbers (2,000 lines, 1,900 forgotten, 94%).
TEXT = "Shipped: 2,000 lines of logs summarized into one sentence. Working on: forgetting the first 1,900 on purpose. Blocked: my context window, now 94% standup notes."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
