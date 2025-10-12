import sys
import os
from pathlib import Path

if not len(sys.argv) > 1:
	exit()

command = sys.argv[1]
if command == "init":
	# .git/ is where everything is stored for git 
	Path(".git").mkdir()

	Path(".git/hooks").mkdir(parents=True, exist_ok=True)
	Path(".git/info").mkdir(parents=True, exist_ok=True)
	Path(".git/objects").mkdir(parents=True, exist_ok=True)
	Path(".git/refs").mkdir(parents=True, exist_ok=True)

	#objects
	Path(".git/objects/info").mkdir(parents=True, exist_ok=True)
	Path(".git/objects/pack").mkdir(parents=True, exist_ok=True)

	#refs
	Path(".git/refs/heads").mkdir(parents=True, exist_ok=True)
	Path(".git/refs/tags").mkdir(parents=True, exist_ok=True)

	#.git/ files
	with open(".git/config", 'w') as f:
		f.write("""[core]
	repositoryformatversion = 0
	filemode = true
	bare = false
	logallrefupdates = true
	ignorecase = true
	precomposeunicode = true
""")
	with open(".git/description", 'w') as f:
		f.write("Unnamed repository; edit this file 'description' to name the repository.")
	with open(".git/HEAD", 'w') as f:
		f.write("ref: refs/heads/main")
	
	#.get/info files
	exclude = r"""# git ls-files --others --exclude-from=.git/info/exclude
# Lines that start with '#' are comments.
# For a project mostly in C, the following would be a good set of
# exclude patterns (uncomment them if you want to use them):
# *.[oa]
# *~
"""
	with open(".git/info/exlude", 'w') as f:
		f.write(exclude)