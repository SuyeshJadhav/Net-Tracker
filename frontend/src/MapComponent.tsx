import { MapContainer, TileLayer, Marker, Popup, Polyline } from 'react-leaflet'
import 'leaflet/dist/leaflet.css'

interface Hop {
	ttl: number;
	ip: string;
	city: string;
	lat: number | null;
	lon: number | null;
	rtt: number | null;
}

interface MapProps {
	hops: Hop[];
}

export default function MapComponent({ hops }: MapProps) {
	// We filter out any hops that "Timed Out" or don't have GPS coordinates
	const visibleHops = hops.filter(h => h.lat !== null && h.lon !== null);

	// To draw lines connecting the routers, we need an array of [lat, lon] arrays
	// const pathCoordinates = visibleHops.map(h => [h.lat, h.lon] as [number, number]);

	const pathCoordinates = visibleHops.map(h => {
		// A fraction of a degree offsets the pin by a few miles visually
		const jitterX = (Math.random() - 0.5) * 0.5;
		const jitterY = (Math.random() - 0.5) * 0.5;
		return [h.lat! + jitterY, h.lon! + jitterX] as [number, number];
	});

	return (
		<MapContainer
			className="w-full h-full"
			center={[39.8283, -98.5795]} // Center of USA
			zoom={4}
			minZoom={2} // Prevents zooming out too far
			maxBounds={[[-90, -180], [90, 180]]} // Locks camera to Earth coordinates
			maxBoundsViscosity={1.0} // Makes the boundary walls feel solid
			scrollWheelZoom={true}
		>
			{/* The dark-mode map tiles from CartoDB */}
			<TileLayer
				attribution='&copy; <a href="https://carto.com/">CartoDB</a>'
				url="https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png"
				noWrap={true} // Stops horizontal infinite scrolling copies
			/>

			{/* YOUR TURN: Loop over `visibleHops` and render a <Marker> for each one! */}
			{visibleHops.map((hop, index) => (
				<Marker key={hop.ttl} position={pathCoordinates[index]}>
					<Popup>
						<strong>Hop {hop.ttl}</strong><br />
						IP: {hop.ip}<br />
						City: {hop.city}<br />
						RTT: {hop.rtt} ms
					</Popup>
				</Marker>
			))}

			{/* This draws the physical line connecting the routers! */}
			{/* {pathCoordinates.length > 1 && (
				<Polyline positions={pathCoordinates} color="#1e3a8a" weight={4} opacity={0.8} />
			)} */}

			{/* Draw individual line segments so we can color-code latency!*/}
			{visibleHops.map((hop, index) => {
				if (index === 0) return null; // Can't draw a line from the first hop to nothing
				const prevHopCoord = pathCoordinates[index - 1]
				const currentHopCoord = pathCoordinates[index]
				// Color logic! 
				// Under 50 ms is green, 50-150 ms is Yellow, >150ms is Red
				let lineColor = "lime"
				if (hop.rtt && hop.rtt > 50) lineColor = "yellow"
				if (hop.rtt && hop.rtt > 150) lineColor = "red"

				return (
					<Polyline
						key={hop.ttl}
						positions={[prevHopCoord, currentHopCoord]}
						color={lineColor}
						weight={4}
						opacity={0.8}
					/>
				)
			})}
		</MapContainer>
	)
}
