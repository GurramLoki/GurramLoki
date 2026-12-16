"""Check one public service and write a local dashboard. Python 3.10+."""
import argparse
import csv
import socket
import time
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean

HOST = "chatgpt.com"
FIELDS = ["utc", "status", "connect_ms"]


def check():
    """Time DNS and TCP setup together. Keep the local IP out of reports."""
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    start = time.perf_counter()
    try:
        with socket.create_connection((HOST, 443), timeout=4) as connection:
            ms = round((time.perf_counter() - start) * 1000, 1)
            return [stamp, "Connected", ms], connection.getsockname()[0]
    except socket.gaierror:
        status = "DNS error"
    except TimeoutError:
        status = "Timeout"
    except OSError:
        status = "Connection failed"
    return [stamp, status, ""], None


def summary(rows):
    times = [ms for _, status, ms in rows if status == "Connected"]
    average = f"{mean(times):.1f} ms" if times else "N/A"
    return f"{len(times)}/{len(rows)} connected", average


def dashboard(rows, live=False):
    count, average = summary(rows)
    stamp, status, _ = rows[-1]
    recent = rows[-30:]
    scale = max([1] + [r[2] for r in recent if r[2] != ""])
    bars = ""
    for utc, state, ms in recent:
        height = max(3, 100 * ms / scale) if ms != "" else 100
        label = f"{utc} · {ms} ms" if ms != "" else f"{utc} · {state}"
        color = "#55ddbd" if ms != "" else "#ff907e"
        bars += f'<i title="{label}" style="height:{height}%;background:{color}"></i>'
    refresh = '<meta http-equiv="refresh" content="3">' if live else ""
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">{refresh}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Network Monitor</title>
<style>
body{{background:#0c1929;color:#f5faff;font:17px system-ui;margin:7vh auto;padding:0 5%;max-width:960px}}
header{{color:#55ddbd;font-weight:bold;letter-spacing:2px}}
section{{display:flex;gap:16px;flex-wrap:wrap}}
article,figure{{background:#182d43;padding:24px;border-radius:16px;margin:0;flex:1}}
b{{display:block;font-size:26px;margin-top:10px}}
figure{{margin-top:20px}}div{{display:flex;align-items:end;gap:5px;height:180px;margin:26px 0;border-bottom:1px solid #829ab0}}
i{{flex:1;max-width:36px;border-radius:4px 4px 0 0}}
p,small{{color:#c1d3e8}}
</style><header>NETWORK MONITOR · {'LIVE' if live else 'REPORT'}</header>
<h1>{HOST} · TCP 443</h1><p>Last check {stamp}</p>
<section><article>Latest result<b>{status}</b></article><article>Session<b>{count}</b></article>
<article>Mean successful time<b>{average}</b></article></section>
<figure>Connection time · last {len(recent)} checks, oldest first
<div>{bars}</div><small>Green = DNS + TCP time (scale up to {scale} ms).
Coral = failed check, no timing. Hover for details.</small></figure>
<p>A failure means this service could not be reached. Other sites may still work.</p></html>"""


def run(count, interval):
    folder = Path("reports")
    folder.mkdir(exist_ok=True)
    path = folder / datetime.now().strftime("session-%Y%m%d-%H%M%S-%f.csv")
    page = path.with_suffix(".html")
    print("Open in your browser:", page.resolve())
    rows = []
    with path.open("x", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(FIELDS)
        try:
            for index in range(count):
                row, ip = check()
                rows.append(row)
                writer.writerow(row)
                file.flush()
                print(*row, "| Local IP:", ip or "unavailable", flush=True)
                if index + 1 < count:
                    page.write_text(dashboard(rows, True), encoding="utf-8")
                    time.sleep(interval)
        except KeyboardInterrupt:
            print("Stopped.")
        finally:
            if rows:
                page.write_text(dashboard(rows), encoding="utf-8")
                print(*summary(rows), "| CSV:", path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=12)
    parser.add_argument("--interval", type=int, default=5)
    args = parser.parse_args()
    if not 1 <= args.count <= 720 or args.interval < 5:
        parser.error("Use 1–720 checks and at least 5 seconds between checks.")
    run(args.count, args.interval)
