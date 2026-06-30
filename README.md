# Judge0
API: **https://ce.judge0.com/**

## Goals
* Self-host a Judge0 instance.
* Submit a student's Python or Java submission alongside a test file.
* Get back pass/fail results matching the JSON format in `SCHEMA.md`.
* Understand what it takes to keep this running reliably.

## Findings

1. **Setup complexity.**  
 What does self-hosting Judge0 actually involve? Walk through what you did: prerequisites, how long it took, and what was confusing or poorly documented. Also note whether the public hosted API is a realistic alternative — cover any rate limits, cost, or data concerns.

2. **Infrastructure requirements.**  
What kind of server does Judge0 need to run comfortably? What happens during a busy period — say, 100 students submitting simultaneously during a lab? What does it mean for a volunteer society to own and operate this long-term: keeping it running, handling updates, dealing with abuse, cost of hosting?

***Docker Statistics***
- Container CPU Usage: 12%/1200% (12 CPUs available)  
With 20 runs, 200%/1200%
- Container memory usage: 2.28GB/15.17GB
- Compose stack:
    - server (judge0/judge0:1.13.1)
    - workers (judge0/judge0:1.13.1)  
    *\* Additional worker nodes can be deployed to process code execution in parallel during traffic spikes*
    - db (postgres:16.2)  
    *\* Stores persistent configuration, submission records, and language metadata.*
    - redis (redis:7.2.4)

3. **End-to-end latency.**  
From submission sent to result received, how long does it take? Break it down: queue wait, execution time, API round-trip. What's the experience like for a student waiting on feedback?

4. **Question and submission workflow.**  
A test file and the corresponding submission code can be appended together to execute the test suite using the user provided solution. The 200 OK Response will be JSON formatted to include:
```
{
    "stdout": [Standard output of the program after execution],  
    "time": [Program’s run time],  
    "memory": [Memory used by the program after execution],
    "stderr": [Standard error of the program after execution],
    "token": [Unique submission token which can be used to get a specific submission],
    "compile_output:" [Compiler output after compilation],
    "message": [If submission status is Internal Error then this message comes from Judge0 itself, otherwise this is status message from isolate],
    "status": [Submission status] 
    {
        "id": [The status code as listed in Statuses.md],
        "description":[A description for the corresponding status code]
    }
}
```

5. **Time and memory limits.**  
How are limits configured — per submission at request time, or set platform-wide? How does Judge0 surface timeouts and memory errors back through the API?

6. **Python and Java support.**  
Confirm both languages work end-to-end. Run submissions/add-two-numbers/correct.py and submissions/add-two-numbers-java/correct.java through your instance and verify you get the expected output. Note any differences in how the two languages behave.

### 🖥 How to demonstrate it
Get a Judge0 instance running locally (Docker is fine) or use the public API for the demo.

The demo should:

1. Submit `submissions/add-two-numbers/correct.py` with the test file `questions/add-two-numbers/tests.py` to Judge0.
2. Poll for or receive the result.
3. Print the JSON output and a plain-text pass/fail verdict.
4. Repeat with `wrong-answer.py` and `broken.py` to confirm the failure and error cases surface correctly.
5. Repeat with the Java question (`submissions/add-two-numbers-java/`) to confirm Java works end-to-end.

A simple script (Python, shell, or Node.js) hitting the Judge0 API is fine. No UI needed.

Include a short written document covering your answers to the questions above, the actual latency numbers you measured, and a frank assessment of what it would take to keep this running as a volunteer-run service.

### ✅ Is it usable for our case?
Determine yes, no, or yes with caveats. If caveats, list the important ones. This is the main thing the team needs from this ticket.

## Repo contents

| Path | Description |
|---|---|
| [SCHEMA.md](SCHEMA.md) | Question format specification |
| [questions/](questions/) | Example questions in the defined schema |
| [submissions/](submissions/) | Sample student submissions used to test grading logic |