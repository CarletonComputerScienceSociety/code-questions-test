# Pyodide Findings
This report contains my findings while using Pyodide to display content onto WebAssembly. This report is not solidified and could be subject to change.

## Test & Submission Workflow
The test and submission workflow follows the current routine in summary:
1. Create the test file
2. Student submits code 
3. Results are shown

The test file runs against the submission inside Pyodide by writing to the solution.py file (i.e., the answer file) and tests.py imports solution.py to run its tests. To receive whether the answer was correct or incorrect, we fetch the tests.py file. Since the user has the ability to run broken code, we surround the code execution in a try-catch state, where catch catches the expected broken code. Moving on, we parse the result from test.py to count the amount of test passes/fails to determine whether the answer they submitted was correct, or whether the test was successful depending on what button the user pressed.

## Startup Time
Cold Startup Time: ~3500ms on average.

Warm Subsequent Execution Time(s): ~800ms on average.

## Missing stdlib Modules

In version 0.29.4, only the Python stdlib is available after importing Pyodide by default. 

The following libraries are included:
- math
- random
- collections
- dataclasses
- typing
- sys
- os
- io

The following libraries have limited functionality:
- hashlib
- decimal
- pydoc
- webbrowser
- zoneinfo
- urllib3 
- requests

The following modules are unavailable:
- curses
- dbm
- ensurepip
- fcntl
- grp
- idlelib
- lib2to3
- msvcrt
- pwd
- resource
- syslog
- termios
- tkinter
- turtle.py
- turtledemo
- venv
- winreg
- winsound

The following modules are included, but do not work:

- multiprocessing
- threading
- sockets
- pty
- tty

Source: https://pyodide.org/en/stable/usage/wasm-constraints.html

## Multi-File Questions
N/A

## Timeout & Infinite Loops
Testing out a counting infinite while loop resulted in the website slowing down severely and essentially crashing. The only way to counteract this is through a Web Worker, where Pyodide runs on a seperate thread. In NodeJS you can use worker_threads which is similar to Web Workers, as well as vm.runInNewContext() with a timeout option. In sum, it is doable in both NodeJS and through a browser Web Worker, but NodeJS offers slightly more control.

## Output Capture
Output is captured by using the Python sys and io modules. The output is stored by sys.stdout = io.StringIO() when the test is executed, and then is retrieved and stored by sys.stdout.getvalue(), and then for formatting is parsed through JSON.

## Browser Deployment Setup
N/A