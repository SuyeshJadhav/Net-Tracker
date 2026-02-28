from scapy.all import IP, ICMP, sr1, conf
import geoip2.database
import asyncio
import time

conf.use_pcap = True

import socket

def traceroute(destination_input):
	# Resolve domain names to IP addresses (e.g., github.com -> 140.82.113.4)
	try:
		destinationIP = socket.gethostbyname(destination_input)
	except socket.gaierror:
		yield {"ttl": 0, "ip": "*", "city": "Invalid Domain", "lat": None, "lon": None, "rtt": None}
		return

	# 1. Build IP layer with the destination IP
	for ttl in range(1, 30):
		ip_layer = IP(dst=destinationIP, ttl=ttl)
		
		# 2. Build the ICMP layer
		icmp_layer = ICMP()

		# 3. Stack the layers together using the '/' operator
		packet = ip_layer/icmp_layer

		print(f"Sending packet to {destinationIP}...")

		# 4. Use sr1 (send and receive 1 pckt) to send our packet and wait for a reply
		# We set a timeout of 2 sec so it doesnt hang forever if the host is down.
		start_time = time.time()
		reply_packet = sr1(packet, timeout=2, verbose=False)
		end_time = time.time()
		rtt_ms = round((end_time - start_time) * 1000, 2)

		# 5. Check if we got a reply
		if reply_packet is None:
			print(f"Request timed out for TTL: {ttl}")
			yield {"ttl": ttl, "ip": "*", "city": "Timeout", "lat": None, "lon": None, "rtt": None}
			continue
		
		# Get the real location
		hop_ip = reply_packet.src
		lat, lon, city = get_location(hop_ip)

		yield {"ttl": ttl, "ip": hop_ip, "city": city, "lat": lat, "lon": lon, "rtt": rtt_ms}

		if hop_ip == destinationIP:
			break

def get_location(ip_address):
	# Skip looking up known local/VPN IP addresses
	if ip_address.startswith("104.28.") or ip_address.startswith("192.168.") or ip_address.startswith("10."):
		return None, None, "Local Router/VPN"

	try:
		# 1. Open a "Reader" for the .mmdb file
		with geoip2.database.Reader('GeoLite2-City.mmdb') as reader:
            
            # 2. Query the database for the given IP
			response = reader.city(ip_address)
            
			# 3. Extract the latitude, longitude, and city name
			lat = response.location.latitude 
			lon = response.location.longitude
			city = response.city.name or response.country.name or "Unknown Location"
            
			return lat, lon, city
	except geoip2.errors.AddressNotFoundError:
		return None, None, "Unknown (Private/Local IP)"
	except Exception as e:
		return None, None, f"Error: {e}"
