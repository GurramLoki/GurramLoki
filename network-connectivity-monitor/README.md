# Network Connectivity Monitor

Can my computer reach chatgpt.com on TCP port 443? This Python tool checks at regular intervals, draws a live chart and saves the results locally. It uses the standard library only.

## Run on Windows

Open a terminal in this folder with Python 3.10 or newer installed.

```powershell
py monitor.py
```

Open the printed HTML path in your browser. The page refreshes every three seconds during the session. By default the monitor runs 12 checks, waiting five seconds between attempts. Press Ctrl+C to finish early. Each run gets its own HTML and CSV files in `reports/`.

For a longer session, run `py monitor.py --count 30 --interval 10`. On Linux or macOS, replace `py` with `python3`.

## Read a result

The [illustrative CSV](sample_report.csv) contains eight checks. Seven connected and one timed out. The seven successful checks averaged 29.4 ms. Counting the timeout as zero would make a worse connection look faster.

| Result | Meaning |
| --- | --- |
| Connected | The computer opened a TCP connection. Green bars show elapsed time including DNS lookup. |
| DNS error | The computer could not resolve the hostname. |
| Timeout | A connection attempt timed out. |
| Connection failed | Another network error occurred, such as a refused connection. |

Coral bars mark failures. Hover over a bar to see its timestamp and result. The chart shows up to 30 recent checks. The summary covers the entire session.

## Scope and privacy

Only one destination is checked. A failure alone cannot tell you whether the whole internet is down. This measures TCP connection setup including name resolution, without testing web content, download speed or ICMP packet loss. The four-second socket timeout applies per connection attempt. DNS and retries may add time.

The local IP appears in the terminal only. Generated reports are excluded from Git. The program contacts the destination without sending login data or an HTTP request.

## Tests

Run `py -m unittest -v` from this folder. The tests use local sockets for successful and refused connections, simulate DNS errors and timeouts, and check CSV and dashboard output. No internet connection is needed for the tests.
