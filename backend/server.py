from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends
import asyncio
from tracer import traceroute
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_db
from db.models import Trace

app = FastAPI()

# the frontend will connect to: ws://localhost:8000/ws/trace/8.8.8.8
# This creates a "WebSocket Endpoint"
@app.websocket("/ws/trace/{ip_address}")
async def trace_endpoint(websocket: WebSocket, ip_address: str):
	# 1. Accept the connection from the frontend
	await websocket.accept()

	# instead of a fake loop we loop over the real TRACEROUTE
	try:
		for hop_data in traceroute(ip_address):
			await websocket.send_json(hop_data)
			await asyncio.sleep(0.5)
	except WebSocketDisconnect:
		print(f"Client disconnected early from trace to {ip_address}")
		return
	
	# # 2. Let's simulate streaming 5 hops over time
	# for i in range(1, 6):

	# 	# We craft a small dictionary of fake data
	# 	fake_hop_data = {
	# 		"ttl": i,
	# 		"ip": f"10.0.0.{i}",
	# 		"lat": 40.7128 + i,
	# 		"lon": -74.0060 + i,
	# 		"city": "New York",
	# 	}

	# 	# 3. Push the data down the WebSocket as JSON!
	# 	await websocket.send_json(fake_hop_data)

	# 	# Wait 1 second before sending the next one to simulate network delay
	# 	await asyncio.sleep(1)
	
	# 4. Close the connection when done
	await websocket.close()

@app.post("/api/traces")
async def create_new_trace(target: str, db: AsyncSession = Depends(get_db)):
	# Create a new blank Trace record
	new_trace = Trace(target=target)

	# Save it to SQLite
	db.add(new_trace)
	await db.commit()
	await db.refresh(new_trace)

	return {
		"id": new_trace.id,
		"target": new_trace.target,
		"status": new_trace.started_at,
	}