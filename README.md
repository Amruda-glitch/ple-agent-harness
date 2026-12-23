
# PLE Engineering Agent Harness

An AI-powered agent harness for solving tasks from Google's Physical Engineering's Last Exam (PLE) benchmark.

## Project Overview

This project implements a multi-agent workflow using three agents:

1. **Planner** – Analyzes the engineering task and creates an execution plan.
2. **Worker** – Executes the plan using available tools and generates deliverables.
3. **Verifier** – Independently checks the generated deliverables and identifies missing requirements.

If verification fails, the system allows additional correction rounds.

## Architecture

```text
Engineering Task
       |
       v
    PLANNER
       |
       v
     WORKER
       |
       v
   DELIVERABLES
       |
       v
   VERIFIER
       |
       +------ PASS ------> Final Result
       |
       +------ FAIL ------> Correction Round
```

## Project Structure

```text
ple-agent-harness/
│
├── serve.py
├── simulate.py
├── taskbridge.py
├── submission.yaml
├── requirements.txt
├── test_function_call.py
├── tests/
│   ├── test_mock_workflow.py
│   └── fixtures/
│       └── sensor_data.csv
├── .gitignore
└── README.md
```

## Technologies Used

- Python
- OpenAI-compatible API
- Multi-agent architecture
- Function calling and tool execution
- Harbor evaluation framework
- Docker
- Hugging Face datasets

## Requirements

- Ubuntu 24.04 / WSL2 or Linux
- Python
- Git
- uv
- Docker
- Hugging Face account with PLE dataset access
- Compatible model API credentials for real model execution

## Installation

### 1. Clone the repository

```bash
git clone git@github.com:Amruda-glitch/ple-agent-harness.git
cd ple-agent-harness
```

### 2. Create virtual environment

```bash
uv venv
```

### 3. Install dependencies

```bash
uv pip install --python .venv/bin/python -r requirements.txt
```

### 4. Configure environment

Create a local environment file:

```bash
nano local.env
```

Configure the required model settings according to your API provider.

Never upload API keys, access tokens, or local environment files to GitHub.

## Testing

The project includes a mock integration test to validate the Planner → Worker → Verifier workflow without real Gemini API calls.

Run:

```bash
MODEL_NAME=mock-model OPENAI_API_KEY=test-key .venv/bin/python tests/test_mock_workflow.py
```

The mock workflow validates a sample battery temperature analysis task.

Expected results:

- Average temperature calculation
- Maximum and minimum temperature identification
- Abnormal sensor detection
- Engineering report generation
- Verification result

Note: The mock test validates the local workflow. It does not prove performance on unseen benchmark tasks.

## Benchmark Dataset

Official dataset:

https://huggingface.co/datasets/google/physical-engineerings-last-exam

Download separately:

```bash
hf auth login
hf download google/physical-engineerings-last-exam --repo-type dataset --local-dir ~/ple-harness/ple-dataset
```

The dataset is intentionally excluded from this GitHub repository.

## Security

Never commit:

- `.env` or `local.env`
- API keys and access tokens
- `.venv/`
- `__pycache__/`
- Hugging Face authentication cache
- Large benchmark datasets

Each developer should configure their own credentials and environment.

## Development Status

- [x] Initial agent harness implementation
- [x] Planner, Worker, and Verifier workflow
- [x] Tool/function-calling integration
- [x] Mock workflow integration test
- [x] Sample engineering report generation
- [ ] Full public benchmark evaluation
- [ ] Performance optimization
- [ ] Hidden benchmark evaluation

## Team Collaboration

1. Clone the private GitHub repository.
2. Create a separate Python environment.
3. Install dependencies.
4. Configure personal API credentials.
5. Run the mock integration test.
6. Commit and push changes through Git.

## License

Add an appropriate license before distributing this project publicly. Follow the repository owner's permissions and competition rules.
