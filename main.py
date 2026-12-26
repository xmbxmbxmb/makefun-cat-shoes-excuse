# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = 'Sorry, my cat is sitting on my shoes with the confidence of a bouncer, and I have not been cleared to leave.'
assert 1 <= len(ENTRY) <= 160

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# End of entry.
# Revision alpha for makefun-cat-shoes-excuse.
# Revision alpha for makefun-cat-shoes-excuse.
# Revision beta for makefun-cat-shoes-excuse.
# Revision beta for makefun-cat-shoes-excuse.
