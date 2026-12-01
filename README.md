# PocketAI

A starter offline-capable chatbot web interface for a locally running language model.

## Architecture
- Frontend: HTML, CSS, JavaScript
- Local web server: Python standard library HTTP server
- Local model runtime: Ollama
- Initial model: qwen2.5:0.5b

## Prerequisites
- Windows 10/11
- Python 3.10+
- Ollama for Windows
- One-time internet access to download the model

## Setup
1. Install Ollama from https://ollama.com/download/windows
2. Open Command Prompt and run:
   `ollama pull qwen2.5:0.5b`
3. Check the model:
   `ollama run qwen2.5:0.5b`
   Type a question, then exit with `/bye`.
4. Open this project folder in File Explorer.
5. Double-click `start.bat`.
6. Open http://localhost:8000 in your browser.

## Offline test
After the model has downloaded and Ollama is installed, disconnect internet.
Keep Ollama and PocketAI running, then send a question from the browser.

## Mobile browser test
Connect phone and laptop to the same Wi-Fi or phone hotspot.
Find laptop IPv4 address using `ipconfig` in Command Prompt.
Open `http://LAPTOP_IPV4:8000` on the phone.
Allow Python through Windows Firewall for private networks if prompted.

## Notes
- In this first version, the model runs on the laptop, not on the phone.
- The phone accesses the laptop server over the local network.
- Do not expose this development server to the public internet.
- The initial model is small and may have limited Hindi/Hinglish quality.
