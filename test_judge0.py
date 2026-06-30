import base64, requests, json, time, sys

def wait_for_submission(token, interval=0.5):

    poll_url = (f"http://localhost:2358/submissions/{token}"
    "?base64_encoded=true"
    )
    # url = f"http://localhost:2358/submissions/{token}"

    while True:
        response = requests.get(poll_url)
        response.raise_for_status()

        data = response.json()
        status = data["status"]["id"]

        if status >= 3:
            return data

        time.sleep(interval)

def fetch_code():
    if len(sys.argv) < 2:
        print("Usage: python3 test_judge0.py <tester.py> <user_submission.py>")
        sys.exit(1)

    parts = []

    # Example files to be appended:
    # code-questions-test/submissions/add-two-numbers/correct.py
    # code-questions-test/questions/add-two-numbers/tests.py

    try:
        for filename in sys.argv[1:]:
            with open(filename, "r", encoding='UTF-8') as f:
                parts.append(f.read())

        combined_code = "\n".join(parts)

        return combined_code

    except FileNotFoundError as e:
        print(f"Could not find {e.filename}")
        return ""

def main():
    # Read user submission & test suite
    source_code = fetch_code()

    encoded_source = base64.b64encode(source_code.encode('utf-8')).decode('utf-8')

    # Define your target local URL and port (change 8080 to match your server's port)
    url = "http://localhost:2358/submissions/?base64_encoded=true"

    # Define the data you want to send
    payload = {
        "source_code": encoded_source,
        "language_id": "71", # Python3 = 71, Java = 62
        "number_of_runs": None,
        "stdin": "Judge0",
        "expected_output": None,
        "cpu_time_limit": None,
        "cpu_extra_time": None,
        "wall_time_limit": None,
        "memory_limit": None,
        "stack_limit": None,
        "max_processes_and_or_threads": None,
        "enable_per_process_and_thread_time_limit": None,
        "enable_per_process_and_thread_memory_limit": None,
        "max_file_size": None,
        "enable_network": None
    }

    # Optional headers (useful for defining content types manually)
    headers = {
        "User-Agent": "PythonPostScript/1.0"
    }

    count = 0
    tests_to_queue = 10

    while(count < tests_to_queue):
        try:
            count += 1
            # 1. Sending data as JSON (Content-Type: application/json)
            print("Sending JSON POST request...")
            response = requests.post(url, json=payload, headers=headers)

            # Check if the request was successful
            response.raise_for_status()
            
            # Print output responses
            print(f"Status Code: {response.status_code}")
            data = response.json()
            token = data["token"]
            print(f"Token: {token}")

            result = wait_for_submission(token)

            print(result["status"]["description"])
            if (result.get("stdout") != None):
                print(base64.b64decode(result.get("stdout")))
            if (result.get("stderr") != None):
                print(base64.b64decode(result.get("stderr")))
            #print(base64.b64decode(result.get("compile_output").encode()).decode())
            #print(result)

        except requests.exceptions.ConnectionError:
            print("Error: Could not connect to localhost. Is your local server running?")
        except requests.exceptions.HTTPError as http_err:
            print(f"HTTP error occurred: {http_err}")
        except Exception as err:
            print(f"An unexpected error occurred: {err}")


if __name__ == "__main__":
    main()