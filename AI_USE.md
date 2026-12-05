


PYTHON ERRORS
-------------

1. Thu Nov 26, 2026, ~00:43
   Error:  /Library/Developer/CommandLineTools/usr/bin/python3: can't open file
           '/Users/ziadtaher/dd2-cover/run.py': [Errno 2] No such file or directory
   When:   First test of run.py (python3 run.py delay x)
   Cause:  run.py had not been created yet
   Fix:    Created run.py

2. Thu Nov 26, 2026, ~01:05
   Error:  Same "No such file or directory" error as above
   When:   Second test of run.py
   Cause:  The file had been saved as cover/ruu.py (wrong name, wrong folder),
           because VS Code had the cover/ folder open instead of dd2-cover/
   Fix:    mv cover/ruu.py run.py, and opened dd2-cover/ in VS Code

3. Thu Nov 26, 2026, ~22:54
   Error:  ImportError: cannot import name 'matches_at' from 'cover.match'
   When:   First test of the matcher (match.py)
   Cause:  The saved match.py had no function named matches_at
           (file not saved yet / function missing or named differently)
   Fix:    Saved the file with matches_at defined at the top level

4. Thu Nov 26, 2026, ~22:58
   Error:  NameError: name 'LIBRARY' is not defined   (match.py, line 85)
   When:   Second test of the matcher
   Cause:  match.py used LIBRARY without importing it
   Fix:    Added "from cover.library import LIBRARY" at the top of match.py


WARNINGS
-------------

5. Thu Nov 26, 2026, ~01:11
    Message: python3 --version -> Python 3.9.6
    Cause:   Terminal's python3 is Apple's Command Line Tools Python; the project
             requires 3.10 or later. Homebrew's Python 3.14 is installed separately
    Status:  Left for later. Test with python3.14 before the final submission

