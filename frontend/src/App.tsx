import { useState } from 'react'
import MapComponent from './MapComponent';

interface Hop {
  ttl: number;
  ip: string;
  city: string;
  lat: number | null;
  lon: number | null;
  rtt: number | null;
}

function App() {
  const [targetIp, setTargetIp] = useState("8.8.8.8");

  const [hops, setHops] = useState<Hop[]>([])

  const startTrace = () => {
    setHops([])

    const ws = new WebSocket(`ws://localhost:8000/ws/trace/${targetIp}`)

    ws.onmessage = (event) => {
      const newHop: Hop = JSON.parse(event.data)

      setHops(prevHops => [...prevHops, newHop])
    }

    ws.onerror = (error) => {
      console.error("Websocket Error: ", error)
    }

  };

  return (
    <div className="w-screen h-screen bg-gray-900 flex flex-col items-center justify-center p-4">

      {/* Search Bar */}
      <div className="z-[9999] absolute top-8 flex items-center gap-2 bg-gray-800 p-2 rounded-lg shadow-xl shadow-black/50 border border-gray-700">
        <input
          type="text"
          value={targetIp}
          onChange={(e) => setTargetIp(e.target.value)}
          className="bg-gray-900 text-green-400 px-4 py-2 font-mono rounded w-64 outline-none border border-transparent focus:border-green-500/50 transition-colors"
          placeholder="IP Address..."
        />
        <button
          onClick={startTrace}
          className="bg-green-600 hover:bg-green-500 text-white font-bold px-6 py-2 rounded transition-colors"
        >
          Trace
        </button>
      </div>

      {/* Map Container Placeholder */}
      <div className="w-full h-full bg-gray-950 rounded-xl overflow-hidden border border-gray-800 flex items-center justify-center">
        <MapComponent hops={hops} />
      </div>

    </div>
  )
}

export default App
