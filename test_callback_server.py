from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Callback Test Server")


@app.post("/callback")
async def receive_callback(data: dict):
    print(f"   Received callback:")
    print(f"   Task ID: {data.get('task_id')}")
    print(f"   Result: {data.get('result')}")
    print(f"   Attempt: {data.get('attempt')}")
    return {"status": "received"}


if __name__ == "__main__":
    print(" Callback server running on http://127.0.0.1:8001")
    uvicorn.run(app, host="127.0.0.1", port=8001)