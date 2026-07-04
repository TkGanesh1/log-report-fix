Analyze the Apache access log located at /app/access.log and generate a JSON report at /app/report.json.

The report must be a valid JSON object containing the keys total_requests, unique_ips, and top_path.

1. Read the access log from /app/access.log.
2. Count the total number of requests.
3. Count the number of unique client IP addresses.
4. Determine the most frequently requested URL path.
5. Write a valid JSON report containing total_requests, unique_ips, and top_path.
6. Save the report to /app/report.json.