# localllm

Local Gemma 4 bootstrap for Apple Silicon with MLX.

## Working model

The active local model path is:

`~/dev/models/gemma4`

This project currently uses a local Gemma 4 patch inside the repo venv's `mlx_lm`
package so `google/gemma-4-E4B-it` can load on this machine. The repo carries
that patch in `src/localllm/vendor_mlx_gemma4.py`, and the CLI wrappers install
it automatically before validation or serving.

## Setup

Use the project venv:

```bash
source .venv/bin/activate
```

## Prepare the model

Validate the local model directory:

```bash
localllm-prepare
```

Copy a different local Gemma 4 directory into the standard target:

```bash
localllm-prepare --source-dir ~/some/other/gemma4
```

## Serve the model

Start the OpenAI-compatible MLX server:

```bash
localllm-serve
```

That serves `~/dev/models/gemma4` on `http://127.0.0.1:8080`.

## Smoke test

```bash
mlx_lm.generate --model ~/dev/models/gemma4 --prompt "hi" --max-tokens 4 --temp 0
```

## OpenClaw

OpenClaw can use the local server as a custom OpenAI-compatible provider.

Use the exact model id returned by:

```bash
curl http://127.0.0.1:8080/v1/models
```

Example `~/.openclaw/openclaw.json` fragment:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "local-gemma4//absolute/path/to/gemma4"
      }
    }
  },
  "models": {
    "mode": "merge",
    "providers": {
      "local-gemma4": {
        "baseUrl": "http://127.0.0.1:8080/v1",
        "apiKey": "mlx",
        "api": "openai-completions",
        "models": [
          {
            "id": "/absolute/path/to/gemma4",
            "name": "Gemma 4 E4B IT (MLX)",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 131072,
            "maxTokens": 8192
          }
        ]
      }
    }
  }
}
```
