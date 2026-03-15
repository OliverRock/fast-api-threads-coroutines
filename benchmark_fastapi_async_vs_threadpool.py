import argparse
import concurrent.futures
import time
from urllib import parse, request


def single_request(url: str) -> None:
    with request.urlopen(url) as response:
        response.read()


def run_benchmark(
    base_url: str,
    endpoint: str,
    total_requests: int,
    concurrency: int,
    delay: float,
) -> dict[str, object]:
    query = parse.urlencode({"delay": delay})
    url = f"{base_url.rstrip('/')}{endpoint}?{query}"

    start = time.perf_counter()

    with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as executor:
        futures = [executor.submit(single_request, url) for _ in range(total_requests)]
        for future in concurrent.futures.as_completed(futures):
            future.result()

    total_elapsed = time.perf_counter() - start
    rps = total_requests / total_elapsed if total_elapsed > 0 else 0.0

    return {
        "endpoint": endpoint,
        "requests": total_requests,
        "total_seconds": round(total_elapsed, 4),
        "requests_per_second": round(rps, 2),
    }


def print_result(result: dict[str, object]) -> None:
    print()
    print(f"Endpoint: {result['endpoint']}")
    print(f"Requests: {result['requests']}")
    print(f"Total time: {result['total_seconds']}s")
    print(f"RPS: {result['requests_per_second']}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple benchmark: async vs threadpool.")
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    parser.add_argument("--requests", type=int, default=200)
    parser.add_argument("--concurrency", type=int, default=50)
    parser.add_argument("--delay", type=float, default=0.2)
    args = parser.parse_args()

    print("Running benchmarks...")
    print("Tip: start app first with:")
    print("  uv run fastapi_async_vs_threadpool_app.py")

    async_result = run_benchmark(
        base_url=args.base_url,
        endpoint="/async-io",
        total_requests=args.requests,
        concurrency=args.concurrency,
        delay=args.delay,
    )
    threadpool_result = run_benchmark(
        base_url=args.base_url,
        endpoint="/threadpool-io",
        total_requests=args.requests,
        concurrency=args.concurrency,
        delay=args.delay,
    )

    print_result(async_result)
    print_result(threadpool_result)

    print()
    print("How to read this:")
    print("- Async route usually scales better for high I/O concurrency.")
    print("- Threadpool route is great for existing sync I/O code.")
    print("- CPU-bound work should move to multiprocessing/background workers.")


if __name__ == "__main__":
    main()
