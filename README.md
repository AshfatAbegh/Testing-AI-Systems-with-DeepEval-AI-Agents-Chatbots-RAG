# Testing AI Systems with DeepEval

This repository demonstrates practical evaluation of AI agents, chatbots, and
retrieval-augmented generation (RAG) systems with
[DeepEval](https://deepeval.com/). It combines working Python examples with
evaluation scripts, so you can compare plain implementations, instrumented
implementations, and measurable quality metrics.

The demo uses an artificial ShopEasy customer-support scenario. It includes
order lookup, refund policies, shipping options, document retrieval, and
multi-turn conversations.

## What you will learn

- How to separate application code from evaluation code
- How to instrument a LangChain agent with DeepEval tracing
- How to evaluate task completion and tool usage
- How to test RAG answers for relevancy, faithfulness, and retrieval quality
- How to evaluate knowledge retention and turn quality in chatbots
- How to use custom, synthesized, and safety-oriented test cases
- How to run red-team attacks for privacy, prompt leakage, and access-control vulnerabilities

## Tech stack

| Area | Technologies |
|---|---|
| Language and runtime | Python 3.10+ |
| AI agent framework | LangChain, LangGraph, LangChain Core |
| LLM providers | Anthropic Claude and OpenAI |
| RAG | Hugging Face embeddings, Sentence Transformers, LangChain in-memory vector store |
| Tool integration | Model Context Protocol (MCP), FastMCP, LangChain MCP adapters |
| Evaluation | DeepEval metrics and tracing |
| Safety and red teaming | DeepTeam |
| Observability | Confident AI through optional DeepEval trace upload |
| Configuration | `python-dotenv` for environment variables |

## Demo architecture

| Component | Purpose |
|---|---|
| `agent_plain.py` | A baseline LangChain support agent without DeepEval instrumentation |
| `agent_instrumented.py` | The same agent with DeepEval tracing and an MCP shipping tool |
| `rag_agent.py` | A RAG support agent backed by an in-memory policy knowledge base |
| `chatbot.py` | A manual multi-turn chatbot using the OpenAI function-calling API |
| `mcp_server.py` | A local FastMCP server that provides shipping options |
| `evals/` | DeepEval and DeepTeam examples covering component, RAG, chatbot, custom, safety, and red-team tests |

```text
User input
   |
   v
Support agent / RAG agent / chatbot
   |
   +-- LangChain/OpenAI model calls
   +-- Local tools or MCP tool
   +-- In-memory order and policy data
   |
   v
DeepEval trace or test case
   |
   v
Metrics, thresholds, and pass/fail reasons
```

## Prerequisites

- Python 3.10 or newer
- An Anthropic API key for the LangChain demos
- An OpenAI API key for OpenAI-based chatbot, judge, and embedding calls
- Optional: a Confident AI API key for uploading traces to the DeepEval dashboard

## Quick start

Clone the repository and enter the demo directory:

```bash
git clone https://github.com/AshfatAbegh/Testing-AI-Systems-with-DeepEval-AI-Agents-Chatbots-RAG.git
cd Testing-AI-Systems-with-DeepEval-AI-Agents-Chatbots-RAG/deepeval-agent-demo
python -m venv .venv
```

Activate the virtual environment:

```bash
# Linux or macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Create a local environment file:

```bash
cp .env.example .env
```

Set the keys in `.env`:

```dotenv
ANTHROPIC_API_KEY=your-anthropic-key
OPENAI_API_KEY=your-openai-key

# Optional
CONFIDENT_API_KEY=your-confident-ai-key
```

Run a demo:

```bash
python agent_plain.py
python agent_instrumented.py
python rag_agent.py
python chatbot.py
```

Run the primary trace and tool evaluation:

```bash
python evals/test_TracingComponentsTest.py
```

Run the RAG evaluation:

```bash
python evals/test_rag_agent.py
```

Run the multi-turn chatbot evaluation:

```bash
python evals/test_chatbot.py
```

Run the red-team security evaluation:

```bash
python evals/test_red_Team_security.py
```

The red-team script uses the `claude-sonnet-4-6` simulator and evaluator, tests
for PII disclosure, prompt leakage, and broken object-level authorization, and
saves the risk assessment to `evals/red_Team_results/`.

> API usage may incur provider charges. The order and policy data is local,
> but model calls, embeddings, and DeepEval judge calls use external APIs.

## Evaluation coverage

| Area | Examples | Metrics |
|---|---|---|
| Agent task completion | `evals/test_TracingComponentsTest.py`, `test_TaskCompletion.py` | `TaskCompletionMetric`, `ToolCorrectnessMetric` |
| Agent quality | `evals/test_multipleEvalsTest.py` | `AnswerRelevancyMetric`, `PromptAlignmentMetric`, `StepEfficiencyMetric` |
| Custom correctness | `evals/test_customMetricEvals.py` | `GEval` |
| RAG | `evals/test_rag_agent.py` | `AnswerRelevancyMetric`, `FaithfulnessMetric`, `ContextualPrecisionMetric`, `ContextualRecallMetric` |
| Multi-turn chat | `evals/test_chatbot.py` | `TurnRelevancyMetric`, `KnowledgeRetentionMetric`, `ConversationCompletenessMetric` |
| Safety and synthesized cases | `evals/test_agent_synthesized.py` | `BiasMetric`, `ToxicityMetric`, `PIILeakageMetric` |
| Red-team security | `evals/test_red_Team_security.py` | PII leakage, prompt leakage, and broken object-level authorization with prompt injection, roleplay, and Base64 attacks |

Each metric uses a threshold. A passing score means the metric exceeded the
configured threshold for that test case; it does not guarantee correct
behavior for every possible input.

## How instrumentation works

The agent demos use these DeepEval tracing patterns:

1. `CallbackHandler` captures LangChain model, tool, and chain spans.
2. The callback handler is passed to `agent.ainvoke()` or `agent.invoke()`.
3. `update_current_trace()` adds output and test metadata to the trace.
4. Evaluation scripts attach metrics and expected values to each golden.

The plain agent remains free of DeepEval code. The instrumented agent keeps
the core behavior while making the execution observable.

## Project structure

```text
.
├── deepeval-agent-demo/
│   ├── agent_plain.py
│   ├── agent_instrumented.py
│   ├── rag_agent.py
│   ├── chatbot.py
│   ├── mcp_server.py
│   ├── policies.txt
│   ├── requirements.txt
│   ├── .env.example
│   └── evals/
│       ├── test_TracingComponentsTest.py
│       ├── test_TaskCompletion.py
│       ├── test_rag_agent.py
│       ├── test_chatbot.py
│       ├── test_chatbot_customreqd.py
│       ├── test_multipleEvalsTest.py
│       ├── test_customMetricEvals.py
│       ├── test_agent_synthesized.py
│       ├── test_red_Team_security.py
│       └── red_Team_results/
└── README.md
```

## Optional Confident AI tracing

Set `CONFIDENT_API_KEY` in `.env` and the DeepEval integrations can send traces
to Confident AI. Traces are optional; local evaluation does not require this
key.

## Troubleshooting

- **Missing API key:** confirm `.env` is inside `deepeval-agent-demo/` and that
  you activated the virtual environment.
- **MCP import or startup error:** reinstall the packages in
  `requirements.txt` and run the server once with `python mcp_server.py`.
- **Model or package API changed:** provider and DeepEval APIs evolve. Pin
  versions if you need a reproducible course or CI environment.
- **Evaluation script cannot import the agent:** run scripts from the
  `deepeval-agent-demo/` directory. Evaluation scripts in `evals/` add the
  project directory to `sys.path`.
- **No trace in Confident AI:** verify `CONFIDENT_API_KEY` and run an
  instrumented script; the plain agent has no DeepEval callback.

## Related documentation

- [Why AI evaluations are needed](deepeval-agent-demo/evals/INTRO_WHY_AI_EVALS.md)
- [Evaluation metrics notes](deepeval-agent-demo/evals/EVAL_METRICS_NOTES.md)
- [Claude Code repository guidance](deepeval-agent-demo/CLAUDE.md)
