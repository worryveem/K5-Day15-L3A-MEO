$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
python scripts/setup_runtime.py
if ($LASTEXITCODE -ne 0) { throw 'Runtime setup failed' }
& ./.runtime/llama/llama-server.exe -m .runtime/qwen2.5-0.5b-instruct-q4_k_m.gguf --host 127.0.0.1 --port 8765 -c 4096 -t 8 --alias Qwen2.5-0.5B-Instruct-Q4_K_M --jinja
