import asyncio
import threading
import time

from fastapi import FastAPI


app = FastAPI(title="Async vs Threadpool Demo")


@app.get("/async-io")
async def async_io(delay: float = 0.2) -> dict[str, object]:
    await asyncio.sleep(delay)
    return {
        "mode": "async",
        "delay": delay,
        "thread": threading.current_thread().name,
    }


@app.get("/threadpool-io")
def threadpool_io(delay: float = 0.2) -> dict[str, object]:
    time.sleep(delay)
    return {
        "mode": "threadpool",
        "delay": delay,
        "thread": threading.current_thread().name,
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("fastapi_async_vs_threadpool_app:app", host="127.0.0.1", port=8000)
