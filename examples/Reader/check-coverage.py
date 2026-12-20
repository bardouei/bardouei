"""Read xccov's JSON report. Require one measured product at or above the threshold."""
import json
import sys
import math

def check(report, name, minimum):
    if not 0 <= minimum <= 100:
        raise ValueError("Coverage threshold must be between 0 and 100")
    hits = [t for t in report["targets"] if t["name"] == name]
    if len(hits) != 1 or hits[0]["executableLines"] < 1:
        raise ValueError(f"Expected one measured target named {name}")
    percent = 100 * hits[0]["lineCoverage"]
    if not math.isfinite(percent) or not minimum <= percent <= 100:
        raise ValueError(f"{name} coverage {percent:.2f}% does not meet {minimum}%")
    print(f"{name} coverage {percent:.2f}% meets {minimum}%")

if __name__ == "__main__":
    try:
        check(json.load(sys.stdin), sys.argv[1], float(sys.argv[2]))
    except (ValueError, KeyError, TypeError, IndexError) as error:
        sys.exit(f"Coverage gate failed: {error}")
