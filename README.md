# NetTrac: Visual Traceroute

A real-time, visual network diagnostic tool that traces the physical path of internet traffic across the globe and maps it on an interactive interface.

## 🚀 Features
- **Real-Time Network Probing:** Crafts raw ICMP packets using Python's `scapy` to incrementally discover network routers (hops) between your machine and a target destination.
- **Geographic Enrichment:** Uses offline MaxMind GeoLite2 databases to instantly translate IP addresses into physical coordinates (Latitude/Longitude) without hitting API rate limits.
- **WebSocket Streaming:** A FastAPI backend streams each discovered hop down to the client immediately via WebSockets, allowing the UI to draw the route dynamically as it happens.
- **Interactive Visualization:** A sleek React frontend using Leaflet maps the path across the world, color-coding the network arcs based on Round Trip Time (RTT) latency.

## 🛠️ Technology Stack
**Backend:**
- **Python 3**
- **FastAPI** (WebSocket server)
- **Scapy** (Raw socket packet crafting)
- **GeoIP2** (Offline IP localization)

**Frontend:**
- **React + TypeScript**
- **Vite** (Build tool)
- **TailwindCSS** (Styling)
- **React-Leaflet** (Map rendering)

## 📦 Installation & Setup

### Prerequisites
Because this tool crafts raw network packets, the backend **must be run with Administrator/Root privileges**. You also need Node.js and Python installed.

### 1. Backend Setup
1. Open a terminal (as Administrator).
2. Navigate to the `backend` directory.
3. Install dependencies:
   ```bash
   pip install "fastapi[standard]" scapy geoip2
   ```
4. Download the `GeoLite2-City.mmdb` file and place it in the `backend` directory.
5. Start the server:
   ```bash
   fastapi dev server.py
   ```

### 2. Frontend Setup
1. Open a second terminal window.
2. Navigate to the `frontend` directory.
3. Install dependencies:
   ```bash
   npm install
   ```
4. Start the development server:
   ```bash
   npm run dev
   ```

## 🎮 How to Use
1. Once both servers are running, open your browser to `http://localhost:5173`.
2. Enter a public IP address (e.g., `8.8.8.8`) or a domain name (e.g., `github.com`) into the search bar.
3. Click **Trace**.
4. Watch as the map instantly traces the geographic path of your packets! Click on the individual nodes to inspect the hop number, IP, location, and latency in milliseconds.
