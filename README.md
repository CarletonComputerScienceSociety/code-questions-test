# Judge0

## Goals
✅ Self-host a Judge0 instance.  
✅ Submit a student's Python or Java submission alongside a test file.  
✅ Get back pass/fail results matching the JSON format in `SCHEMA.md`.  
❔ Understand what it takes to keep this running reliably.  

## Findings

1. **Setup complexity.**  
Here's some information on what is involved with self-hosting Judge0 based on my own setup experience:

***Steps***:  
Clone this repository to replicate the self-hosted judge0 instance I used, otherwise you can follow the instructions listed [here].(https://github.com/judge0/judge0/blob/master/CHANGELOG.md#deployment-procedure)
```
git clone [URL]
cd [REPOSITORY]
```
Run all services and wait a few seconds until everything is initialized:
```
docker-compose up -d db redis
sleep 10s
docker-compose up -d
sleep 5s
```
A Judge0 CE v1.13.1 instance is now up and running; visit docs at `http://<IP ADDRESS OF YOUR SERVER, OR LOCALHOST>:2358/docs` to confirm the instance is working as expected.

To test python code execution, you can use the following commands:
```
python3 test_judge0.py ./submissions/add-two-numbers/broken.py questions/add-two-numbers/tests.py

python3 test_judge0.py ./submissions/add-two-numbers/correct.py questions/add-two-numbers/tests.py

python3 test_judge0.py ./submissions/add-two-numbers/wrong-answer.py questions/add-two-numbers/tests.py

python3 test_judge0.py ./submissions/reverse-string/broken.py questions/reverse-string/tests.py

python3 test_judge0.py ./submissions/reverse-string/correct.py questions/reverse-string/tests.py

python3 test_judge0.py ./submissions/reverse-string/wrong-answer.py questions/reverse-string/tests.py
```
A sample of Java code submitted through the [Dummy Client](http://localhost:2358/dummy-client):
```
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        Tests.main(args);
    }
}

// SOLUTION (user provided)

class Solution {
    public static int add(int a, int b) {
        return a + b;
    }
}

class Tests {
    static int passed = 0;
    static int failed = 0;
    static List<String> failures = new ArrayList<>();

    static void run(String name, int got, int expected) {
        if (got == expected) {
            passed++;
        } else {
            failed++;
            failures.add(
                "{\"test\": \"" + name + "\", \"message\": \"expected " + expected + " got " + got + "\"}"
            );
        }
    }

    public static void main(String[] args) {
        run("test_positive",      Solution.add(1, 2),     3);
        run("test_both_negative", Solution.add(-3, -4),  -7);
        run("test_zero",          Solution.add(0, 0),     0);
        run("test_mixed",         Solution.add(-1, 5),    4);
        run("test_large",         Solution.add(100, 200), 300);

        StringBuilder sb = new StringBuilder();
        sb.append("{\"passed\": ").append(passed);
        sb.append(", \"failed\": ").append(failed);
        sb.append(", \"failures\": [");
        for (int i = 0; i < failures.size(); i++) {
            if (i > 0) sb.append(", ");
            sb.append(failures.get(i));
        }
        sb.append("]}");
        System.out.println(sb.toString());
        System.exit(failed);
    }
}
```

***Prerequisites***:
- Judge0 Docker image size: 3.295GB
- Base storage: 20GB
- Recommended storage: >=50GB
- Base RAM: 2GB
- Recommended RAM: >=4GB
- Base CPU: 2vCPU
- Recommended CPU: >=4vCPU

***Time***:
- Editing judge0 (CONF file) & docker compose (YAML source): ≈15 mins
- Judge0 works well with minimum technical setup requirements, making deployment fairly quick.

***Potential Roadblocks***:
- I appended two python scripts together so they are submitted as a single file for code execution. This means that I had to tweak the test file so that it wasn't importing the user submission, it simply used the user-defined functions within the test suite as a single file.
- Judge0 has only been tested on Linux and might not work well on other systems (if at all)
- Implementing some kind of UI, or using an external code editor (Monaco, CodeMirror, Ace), will require development as well as regular maintenance.

***Hosted API***:
- RapidAPI
  - Basic: $0.0017/use
  - Pro: $44.99/mo (2000 submissions/day)
  - Ultra: $89.99/mo (5000 submissions/day)
  - Mega: $169.99/mo (10000 submissions/day)
  - \+ Bandwidth Platform fee (10240MB/mo + $0.001/ per 1MB)

2. **Infrastructure requirements.**    
Further testing is needed to determine any issues that might arise during spikes in traffic.   
Implementing a pseudo-IDE or code editor may take some time for developers, based on server/hardware restrictions, instance requirements, and potentially refactoring existing website code. Security/software updates will be dependent on the latest Docker image. And an effective method to prevent misuse (ie: input validation, infinite loops, bots) will need to be considered - on top of what can be mitigated through the Judge0 configuration file.


***My Docker Statistics***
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
Average Code Execution Time: 0.02 seconds  
More testing needs to be done for concurrent submissions, queuing, and multi-user wait times.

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
The `judge0.conf` file allows you to customize server, workers, server access, authorization, redis, postgreSQL, submission, and rails configurations. For submissions, platform-wide settings include CPU time, max memory, max stack, max processes/threads, file size, number of runs, and more. It is also possible to tweak these settings per submission using JSON formatted HTTP requests - these can be added to specific submissions based on how it is implemented within the question repository.  
Judge0 surfaces timeouts and memory errors back through the API within the 200 OK Response using JSON formatting to list `stdout`, `stderr`, `message`, and `status` fields.

6. **Python and Java support.**   
A python script has been created for the purposes of testing Python code execution, while I have manually used the [Localhost Dummy Client](http://localhost:2358/dummy-client) to verify Java code execution (similar method of combining the user submission and the test files). Compiler flags and command line arguments can also be added to submissions within the POST request.

\* Make sure to update the variables `REDIS_PASSWORD` and `POSTGRES_PASSWORD` in the `judge0.conf` file before deploying to a production environment.


### ✅ Is it usable for our case?
Depending on available computing resources for CCSS, I believe that this option is feasible (with the caveats listed above), but would need further testing to determine weakpoints during periods of high traffic (ie: during exams).

## Repo contents

| Path | Description |
|---|---|
| [SCHEMA.md](SCHEMA.md) | Question format specification |
| [LANGUAGES.md](LANGUAGES.md) | Supported/Active Languages |
| [LINKS.md](LINKS.md) | Documentation & Localhost Links |
| [STATUSES.md](STATUSES.md) | Status codes returned after code execution |
| [questions/](questions/) | Example questions in the defined schema |
| [submissions/](submissions/) | Sample student submissions used to test grading logic |
| [Python Test Script](test_judge0.py) | Reads an example python code submission as well as the corresponding tester file, appending them together and submitting as a JSON payload to the Judge0 instance for code execution |