# DeepEval Agent and RAG Evaluation Demo

This directory contains the working examples and evaluation scripts for the
repository. Start with the
[project README](../README.md) for prerequisites, setup, architecture,
execution commands, and metric coverage.

## Quick examples

```bash
python -m pip install -r requirements.txt
cp .env.example .env

python agent_plain.py
python agent_instrumented.py
python rag_agent.py
python chatbot.py

python evals/test_TracingComponentsTest.py
python evals/test_rag_agent.py
python evals/test_chatbot.py
```
