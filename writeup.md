## Petar Miketa – SSH Log Analyzer (Brute-force Detection)

## Theoretical Background

Secure Shell (SSH) is a widely used protocol for remote system administration. Due to its popularity and direct exposure to the internet, SSH services are a common target for automated brute-force attacks.

These attacks rely on repeatedly attempting authentication using common usernames and password combinations. While individual failed attempts may appear harmless, a high number of failures from the same source often indicates malicious behavior.

System logs play a crucial role in detecting such activity, as every authentication attempt leaves a trace that can later be analyzed.

## Authentication Logs

On Linux-based systems, SSH authentication events are recorded in log files such as `auth.log`. Each log entry contains structured information, including:

- Timestamp of the event
- Authentication result (success or failure)
- Username involved
- Source IP address

By examining these logs, it is possible to reconstruct attacker behavior without interacting directly with the running service.

## Detection Strategy

This project focuses on detecting brute-force attempts by analyzing failed authentication events.  
The detection logic is intentionally rule-based and simple:

- Only failed login attempts are considered
- Failed attempts are grouped by source IP address
- If the number of failures from a single IP exceeds a defined threshold, the IP is flagged as suspicious

## Threshold Concept

A configurable threshold is used to reduce false positives. Occasional failed logins can occur during normal usage, such as mistyped passwords or outdated credentials.

By requiring multiple failures before raising an alert, the tool avoids flagging legitimate users while still identifying clear brute-force patterns. The threshold value can be adjusted depending on the sensitivity of the environment.

## Log Parsing and Analysis

The log file is processed line by line. Only entries containing failed authentication attempts are selected for analysis.

Regular expressions are used to extract IP addresses from relevant log entries. The extracted data is then aggregated to count how many times each IP appears in the failed login records.

This aggregation step transforms raw log data into actionable security information.

## Reporting and Output

The analyzer produces a human-readable report in the terminal, displaying:

- Total number of failed attempts
- Number of unique IP addresses involved
- Top IP addresses by failed login count
- Alerts for IPs exceeding the defined threshold
- Recommended security mitigation steps

In addition to terminal output, the results can be exported as a structured JSON file. This format allows further automation or integration with external monitoring systems.