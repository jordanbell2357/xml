# server.py

import asyncio
import websockets

async def handle_connection(websocket):
    async for message in websocket:
        print(message)

async def main():
    async with websockets.serve(
        handle_connection, "localhost", 8000
    ) as server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())