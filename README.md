# SSH Log Analyzer CLI

A simple Python CLI tool for analyzing SSH authentication logs and detecting potential brute-force attacks.

This project is educational in nature and demonstrates how security teams analyze system logs to identify suspicious behavior such as repeated failed login attempts.  
The author takes no responsibility for any misuse of this tool.

## Features

- Detect failed login attempts
- Identify suspicious IP addresses based on configurable thresholds
- Display top attacking IPs
- Generate security alerts
- Export results to JSON

## Usage

Analyze a log file using the default threshold:

```bash
python analyzer.py --file logs/sample_auth.log
```

Set a custom alert threshold:

```bash
python analyzer.py --file logs/sample_auth.log --threshold 3
```

Export the analysis report to JSON:

```bash
python analyzer.py --file logs/sample_auth.log --export report.json
```
# SSH Log Analyzer CLI

A simple Python CLI tool for analyzing SSH authentication logs and detecting potential brute-force attacks.

This project is educational in nature and demonstrates how security teams analyze system logs to identify suspicious behavior such as repeated failed login attempts.  
The author takes no responsibility for any misuse of this tool.

## Features

- Detect failed login attempts
- Identify suspicious IP addresses based on configurable thresholds
- Display top attacking IPs
- Generate security alerts
- Export results to JSON

## Usage

Analyze a log file using the default threshold:

```bash
python analyzer.py --file logs/sample_auth.log
```

Set a custom alert threshold:

```bash
python analyzer.py --file logs/sample_auth.log --threshold 3
```

Export the analysis report to JSON:

```bash
python analyzer.py --file logs/sample_auth.log --export report.json
```

## Screenshots

### CLI Help & Usage Overview
![SSH Analyzer Help](docs/screenshots/ssh1.png)

### Brute-force Detection Results
![Brute-force Detection](docs/screenshots/ssh2.png)

### JSON Export of Analysis Report
![JSON Export](docs/screenshots/ssh3.png)


## Logs

The `sample_auth.log` file is provided as an example for testing and demonstration purposes.  
Feel free to delete it or replace it with real SSH authentication logs.

— Petar Miketa