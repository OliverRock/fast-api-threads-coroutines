# FastAPI Async vs Threadpool Benchmark

Very small demo to compare:
- `async def` endpoint: `/async-io`
- sync `def` endpoint (threadpool): `/threadpool-io`


## Run the server

```bash
uv run fastapi_async_vs_threadpool_app.py
```

## Run the benchmark

In another terminal:

```bash
uv run benchmark_fastapi_async_vs_threadpool.py
```

Optional args:

```bash
uv run benchmark_fastapi_async_vs_threadpool.py \
  --requests 200 \
  --concurrency 50 \
  --delay 0.2
```

## What to look at

- Compare total time and RPS for each endpoint.
- For simulated I/O load, async usually scales better at high concurrency.

## Results (from local runs)

Using `--delay 1` with equal requests and concurrency:

| Requests | Concurrency | Async total time | Async RPS | Threadpool total time | Threadpool RPS | Threadpool slower by |
|---|---:|---:|---:|---:|---:|---:|
| 10 | 10 | 1.0129s | 9.87 | 1.0169s | 9.83 | 1.00x |
| 100 | 100 | 1.0376s | 96.38 | 3.0364s | 32.93 | 2.93x |
| 1000 | 1000 | 1.2015s | 832.32 | 25.2891s | 39.54 | 21.05x |

Raw commands used:

```bash
python benchmark_fastapi_async_vs_threadpool.py --requests 10 --concurrency 10 --delay 1
python benchmark_fastapi_async_vs_threadpool.py --requests 100 --concurrency 100 --delay 1
python benchmark_fastapi_async_vs_threadpool.py --requests 1000 --concurrency 1000 --delay 1
```
