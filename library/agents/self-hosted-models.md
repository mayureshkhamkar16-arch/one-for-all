---
name: self-hosted-models
description: Runs open-weight models on your own hardware behind an OpenAI-compatible endpoint, sized and tested on real tasks; use for privacy or cost.
category: agents
triggers: [self hosted llm, local model, run llm locally, ollama, vllm, llama.cpp, open weight model, on premise llm]
agents: [ai-engineering-master, devops-master, model-router]
---
# Run Self-Hosted Models for Agents

An open-weight model served on hardware you control, through an OpenAI-compatible API, with measured quality and speed on your own tasks before agents depend on it.

## When to use
- Data must not leave your network or region.
- High-volume, simple tasks where hosted API cost is too high.
- Offline or air-gapped environments.
- You want a fallback when a hosted provider is down.

## Steps
1. Define the tasks and quality bar first: run your eval set (or 20 real tasks) against a hosted model to get a reference score.
2. Size the hardware: model weights need roughly parameters times bytes per parameter (about 2 bytes at 16-bit, about 0.5 to 0.6 at 4-bit quantization) plus memory for the context (KV cache), which grows with context length and concurrent requests.
3. Pick a runtime:
   - Laptop or single machine: Ollama (`ollama pull <model>`, `ollama run <model>`), serving an OpenAI-compatible API at `http://localhost:11434/v1`.
   - CPU or small GPU with GGUF files: llama.cpp `llama-server -m model.gguf -c 8192 --port 8080`.
   - GPU servers with many users: vLLM `vllm serve <model> --max-model-len 16384 --gpu-memory-utilization 0.9`, and `--tensor-parallel-size` across GPUs.
4. Check the model license for your use (commercial use, user limits, attribution).
5. Point agents at the endpoint through the same client code with a base URL and a placeholder key from env, so switching back to hosted is a config change.
6. Verify tool calling: many agent loops need function calling or JSON output. Test that the model and runtime produce valid tool calls; some need a specific chat template or a tool-call parser setting.
7. Run the eval set. Compare pass rate, latency (time to first token and tokens per second) and cost per task against the hosted reference.
8. Operate it: put the server behind authentication on internal networks only, set request timeouts and max tokens, monitor GPU memory and queue length, and pin model and runtime versions.

## Checks (done when)
- The model fits in memory at the target context length and concurrency without swapping.
- Tool calls or structured outputs parse correctly across the eval set.
- Quality, latency and cost are recorded next to the hosted reference.
- The endpoint is not exposed publicly without authentication.
- The license was checked for the intended use.

## Pitfalls
- Choosing by benchmark leaderboard alone: test on your tasks.
- Too-aggressive quantization: quality drops on reasoning and tool use. Compare at least two levels.
- Default small context lengths in local runtimes: prompts get silently truncated. Set context explicitly.
- Exposing the API port on a public interface: anyone can use your GPUs. Bind to internal networks.
