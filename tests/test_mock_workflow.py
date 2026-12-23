import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import asyncio
import json
from types import SimpleNamespace

import simulate
import serve


class FakeFunction:
    def __init__(self, name, arguments):
        self.name = name
        self.arguments = json.dumps(arguments)


class FakeToolCall:
    def __init__(self, name, arguments, call_id):
        self.id = call_id
        self.type = "function"
        self.function = FakeFunction(name, arguments)


class FakeMessage:
    def __init__(self, content="", tool_calls=None):
        self.content = content
        self.tool_calls = tool_calls or []

    def model_dump(self, exclude_none=True):
        result = {"role": "assistant", "content": self.content}
        if self.tool_calls:
            result["tool_calls"] = [
                {
                    "id": call.id,
                    "type": "function",
                    "function": {
                        "name": call.function.name,
                        "arguments": call.function.arguments,
                    },
                }
                for call in self.tool_calls
            ]
        return result


class MockModel:
    def __init__(self):
        self.stage = "planner"
        self.worker_step = 0
        self.verifier_step = 0

    async def create(self, **kwargs):
        messages = kwargs["messages"]
        last = messages[-1]

        # Planner: provide a plan without modifying files.
        if self.stage == "planner":
            self.stage = "worker"
            message = FakeMessage(
                "Plan: Read sensor_data.csv, calculate average, "
                "maximum and minimum temperatures, identify readings "
                "above 40 C, write engineering_report.txt, and verify it."
            )

        # Worker: read the CSV first.
        elif self.stage == "worker" and self.worker_step == 0:
            self.worker_step += 1
            message = FakeMessage(
                tool_calls=[
                    FakeToolCall(
                        "read_file",
                        {"path": "sensor_data.csv"},
                        "worker_read_csv",
                    )
                ]
            )

        # Worker: calculate metrics and write the report.
        elif self.stage == "worker" and self.worker_step == 1:
            self.worker_step += 1
            command = (
                "python3 - <<'PY'\n"
                "import csv, statistics\n"
                "with open('sensor_data.csv') as f:\n"
                "    rows = list(csv.DictReader(f))\n"
                "values = [float(r['temperature_c']) for r in rows]\n"
                "abnormal = [r['sensor_id'] for r in rows "
                "if float(r['temperature_c']) > 40]\n"
                "report = (\n"
                "    'BATTERY TEMPERATURE ENGINEERING REPORT\\n'\n"
                "    f'Sensor count: {len(values)}\\n'\n"
                "    f'Average temperature: {statistics.mean(values):.2f} C\\n'\n"
                "    f'Maximum temperature: {max(values):.1f} C\\n'\n"
                "    f'Minimum temperature: {min(values):.1f} C\\n'\n"
                "    f'Abnormal sensors above 40 C: {\", \".join(abnormal)}\\n'\n"
                "    'Recommendation: Inspect sensor S6 and investigate its "
                "battery cooling condition.\\n'\n"
                ")\n"
                "with open('engineering_report.txt', 'w') as f:\n"
                "    f.write(report)\n"
                "print(report)\n"
                "PY"
            )
            message = FakeMessage(
                tool_calls=[
                    FakeToolCall(
                        "bash",
                        {"command": command},
                        "worker_calculate",
                    )
                ]
            )

        # Worker: reopen the report to check it.
        elif self.stage == "worker" and self.worker_step == 2:
            self.worker_step += 1
            message = FakeMessage(
                tool_calls=[
                    FakeToolCall(
                        "read_file",
                        {"path": "engineering_report.txt"},
                        "worker_read_report",
                    )
                ]
            )

        # Worker: finish and pass control to the verifier.
        elif self.stage == "worker":
            self.stage = "verifier"
            message = FakeMessage(
                "Created engineering_report.txt. Calculated the "
                "temperature statistics and identified S6 as abnormal."
            )

        # Verifier: inspect the report independently.
        elif self.stage == "verifier" and self.verifier_step == 0:
            self.verifier_step += 1
            message = FakeMessage(
                tool_calls=[
                    FakeToolCall(
                        "read_file",
                        {"path": "engineering_report.txt"},
                        "verifier_read_report",
                    )
                ]
            )

        # Verifier: check the actual tool output.
        else:
            report = last.get("content", "")
            required = [
                "31.52",
                "45.7",
                "28.5",
                "S6",
            ]
            passed = all(value in report for value in required)

            message = FakeMessage(
                "PASS" if passed else
                "1. Report is missing one or more expected results."
            )

        return SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=message,
                    finish_reason="tool_calls" if message.tool_calls else "stop",
                )
            ],
            usage=None,
        )


async def main():
    session = simulate.FakeSession()
    session.workdir.mkdir(parents=True, exist_ok=True)

    import shutil
    shutil.copy2(
        "tests/fixtures/sensor_data.csv",
        session.workdir / "sensor_data.csv",
    )

    mock = MockModel()
    serve.client.chat.completions.create = mock.create

    print("\n========== MOCK PLE WORKFLOW ==========")
    print("No Gemini API calls will be made.")
    print("Model: Local Mock Model")

    summary = await serve.solve(session)

    print("\n========== FINAL SUMMARY ==========")
    print(summary)

    report = session.workdir / "engineering_report.txt"

    if report.exists():
        print("\n========== ENGINEERING REPORT ==========")
        print(report.read_text())
    else:
        print("\nERROR: Report was not created.")

    print("\n========== SIMULATION COMPLETE ==========")


if __name__ == "__main__":
    asyncio.run(main())
