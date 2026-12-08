# Assignment: Host a Python Web Application Locally and Expose It Using ngrok

**Student:** Md. Saiful Islam

## Environment
- Python 3.13.5, pip 26.2.1
- Project folder: `flask-ngrok-assignment` with virtual environment `.venv`
- Flask 3.1.3 (see `requirements.txt`)
- ngrok 3.39.11 (authtoken configured, `ngrok config check` reports a valid config)

## Application
`app.py` is a Flask application with two routes:
- `/`: homepage with a custom welcome message
- `/about`: information about the application

It listens on `0.0.0.0:5000`, so it can be reached through localhost and through the machine's LAN IP.

Run:
```
.venv\Scripts\activate
python app.py
ngrok http 5000
```

## Public URL
**https://sandfly-machine-neil.ngrok-free.dev**

## Screenshots (`screenshots/` folder)
| # | File | Shows |
|---|------|-------|
| 1 | `1_flask_running_terminal.png` | Flask app running in the terminal (with request logs) |
| 2 | `2_localhost_home.png` | Homepage at http://localhost:5000 |
| 2b | `2b_localhost_about.png` | `/about` at http://localhost:5000/about |
| 2c | `2c_local_ip_access.png` | App opened through the local IP http://192.168.1.22:5000 |
| 3 | `3_ngrok_public_url_home.png` | Homepage through the ngrok public URL |
| 3b | `3b_ngrok_public_url_about.png` | `/about` through the ngrok public URL |
| 4 | `4_ngrok_active_tunnel.png` *(to be added)* | ngrok terminal showing the active tunnel |
| 4b | `4b_ngrok_web_inspector.png` | ngrok web inspector (127.0.0.1:4040): tunnel online, requests served |
| 6a | `6a_public_url_app_stopped_502.png` | Public URL with the Flask app stopped: ERR_NGROK_8012 / 502 |
| 6b | `6b_public_url_app_restarted.png` | Public URL works again after restarting the app |

## Task 6: Testing and Troubleshooting Observations
1. **App stopped, tunnel still running:** The public URL still resolves, but ngrok returns **502 Bad Gateway (ERR_NGROK_8012)**. Traffic reaches the ngrok agent, but nothing is listening on `localhost:5000` ("connection actively refused").
2. **App restarted:** The same public URL works again right away. No change to ngrok is needed.
3. **ngrok tunnel stopped:** The public URL goes offline (ngrok shows an "endpoint offline" error, ERR_NGROK_3200). The app still works through localhost and the LAN IP, because only the internet path is gone.
4. **ngrok restarted:** The tunnel comes back.
5. **Did the URL change?** No. On the current ngrok free plan each account gets one static dev domain (`*.ngrok-free.dev`), so the URL stays the same after a restart. With older ngrok versions, or without a static domain, a new random URL was generated each time.
6. **localhost vs private IP vs public URL:**
   - **localhost (127.0.0.1):** the loopback address. Only the same computer can use it, and the traffic never leaves the machine.
   - **Private IP (192.168.1.22):** the machine's address on the local network (LAN). Other devices on the same Wi-Fi/LAN can reach it, but it can't be routed on the internet (behind NAT/router).
   - **Public URL (https://sandfly-machine-neil.ngrok-free.dev):** a domain on the internet hosted by ngrok's servers. Anyone, on any network, can reach it, and ngrok forwards the traffic to the local app.

## How ngrok makes a local application accessible over the internet
A computer at home or in an office normally sits behind a router that uses NAT and a firewall. It has no public IP address, and incoming connections from the internet are blocked, so nobody outside the LAN can reach `localhost:5000` directly.

ngrok gets around this with a **reverse tunnel**. When you run `ngrok http 5000`, the ngrok agent on your machine opens an **outbound**, encrypted (TLS) connection to ngrok's cloud servers (the ngrok edge). Outbound connections are allowed by routers and firewalls, so you don't need port forwarding or router configuration. ngrok's cloud then gives you a public HTTPS URL.

When someone opens that URL, their request goes to ngrok's edge server. The edge sends it down the existing tunnel to the agent on your computer, and the agent passes it to `localhost:5000`. Flask's response travels back the same way to the visitor. ngrok also handles HTTPS certificates and shows every request in its web inspector at `http://127.0.0.1:4040`.
