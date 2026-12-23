import asyncio
import os
import subprocess
import shutil
from pathlib import Path

import serve


class FakeSession:
    def __init__(self):
        self.instruction = """
Analyze the battery temperature sensor data in sensor_data.csv.

Requirements:
1. Read all sensor measurements.
2. Calculate the average temperature, maximum temperature,
   and minimum temperature.
3. Identify every sensor reading above 40 degrees Celsius.
4. Create a report named engineering_report.txt.
5. Include the calculations, abnormal sensor IDs, and
   a short engineering recommendation.
6. Do not modify the original CSV file.
"""
        self.workdir = Path("/tmp/ple_sim_task")
        self.final_message = ""
        self.logs = []

    def time_left(self):
        return None

    async def log(self, message):
        self.logs.append(message)
        print(f"\n[AGENT LOG] {message[:300]}")

    async def usage(
        self,
        model,
        input_tokens=0,
        output_tokens=0,
        cache_read_tokens=0,
    ):
        print(
            f"[USAGE] {model}: "
            f"input={input_tokens}, "
            f"output={output_tokens}, "
            f"cached={cache_read_tokens}"
        )

    async def exec(self, command, timeout_sec=120):
        result = subprocess.run(
            ["bash", "-c", command],
            cwd=self.workdir,
            capture_output=True,
            text=True,
            timeout=timeout_sec,
        )

        return {
            "exit_code": result.returncode,
            "output": result.stdout + result.stderr,
            "truncated": False,
            "timed_out": False,
        }

    async def read_file(self, path):
        target = (self.workdir / path).resolve()
        target.relative_to(self.workdir.resolve())
        return target.read_bytes()

    async def write_file(self, path, content):
        target = (self.workdir / path).resolve()
        target.relative_to(self.workdir.resolve())
        target.parent.mkdir(parents=True, exist_ok=True)
        data = content.encode("utf-8")
        target.write_bytes(data)
        return len(data)


async def main():
    session = FakeSession()
    session.workdir.mkdir(parents=True, exist_ok=True)
    shutil.copy2("tests/fixtures/sensor_data.csv", session.workdir / "sensor_data.csv")

    print("Starting local PLE simulation...")
    print("Model:", serve.MODEL)
    print("Task folder:", session.workdir)

    summary = await serve.solve(session)

    print("\n========== FINAL SUMMARY ==========")
    print(summary)

    report = session.workdir / "engineering_report.txt"

    if report.exists():
        print("\n========== ENGINEERING REPORT ==========")
        print(report.read_text(encoding="utf-8"))
    else:
        print("\nWARNING: Engineering report was not created.")

    print("\n========== SIMULATION COMPLETE ==========")


if __name__ == "__main__":
    asyncio.run(main())
