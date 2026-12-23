import requests
import time
import statistics

# API endpoint
API_URL = "http://127.0.0.1:8000/draft"

# Existing ticket ID from SQLite
TICKET_ID = 1

# Number of requests
TOTAL_REQUESTS = 10

response_times = []
failed_requests = 0


print("\nStarting API Load Test...")
print(f"Total Requests: {TOTAL_REQUESTS}")
print("-" * 45)


for request_number in range(1, TOTAL_REQUESTS + 1):

    start_time = time.perf_counter()

    try:
        response = requests.post(
            API_URL,
            json={"ticket_id": TICKET_ID},
            timeout=120
        )

        end_time = time.perf_counter()

        elapsed_time = end_time - start_time

        if response.status_code == 200:
            response_times.append(elapsed_time)

            print(
                f"Request {request_number}: "
                f"{elapsed_time:.2f} seconds - SUCCESS"
            )

        else:
            failed_requests += 1

            print(
                f"Request {request_number}: "
                f"HTTP {response.status_code} - FAILED"
            )

    except requests.RequestException as error:

        failed_requests += 1

        print(f"Request {request_number}: FAILED - {error}")


print("\n" + "=" * 45)
print("LOAD TEST RESULTS")
print("=" * 45)

successful_requests = len(response_times)

print(f"Total Requests: {TOTAL_REQUESTS}")
print(f"Successful Requests: {successful_requests}")
print(f"Failed Requests: {failed_requests}")

if response_times:

    average_time = statistics.mean(response_times)

    print(f"Average Response Time: {average_time:.2f} seconds")
    print(f"Minimum Response Time: {min(response_times):.2f} seconds")
    print(f"Maximum Response Time: {max(response_times):.2f} seconds")

    if average_time <= 2:
        print("\nPerformance Target: PASSED")
    else:
        print("\nPerformance Target: NOT MET (Average exceeds 2 seconds)")

else:
    print("\nNo successful requests. Performance could not be calculated.")