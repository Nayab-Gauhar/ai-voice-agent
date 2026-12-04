# AI Voice Agent

A browser-based **real-time voice assistant** built with FastAPI WebSockets, Deepgram speech recognition, an OpenRouter-backed LLM agent, and Sarvam text-to-speech. It also includes a **read-only Gmail integration** so users can ask questions about their email.

The current application is focused on browser microphone input and audio responses. It is not yet a complete inbound/outbound telephone agent.

## Features

- **Live browser audio:** A web interface captures microphone audio and streams it to the FastAPI backend over WebSockets.
- **Speech-to-text:** Deepgram Nova-3 produces interim and final transcripts.
- **Conversational agent:** A LangChain agent generates concise spoken responses.
- **Gmail tools:** The agent can search Gmail and retrieve messages or threads using read-only Gmail scopes.
- **Text-to-speech:** Sarvam Bulbul converts the assistant's response into audio and streams it back to the browser.
- **Conversation state:** An in-memory checkpointer keeps context for a WebSocket session while the process is running.
- **Health endpoint:** A simple `/health` endpoint is available for service checks.
- **Docker support:** A Dockerfile is included for containerised deployment.

## Architecture

```mermaid
flowchart TD
    A[Browser microphone] -->|Audio chunks| B[FastAPI WebSocket /ws]
    B --> C[Deepgram Nova-3 STT]
    C -->|Final transcript| D[LangChain agent]
    D <--> E[Read-only Gmail tools]
    D -->|Assistant text| F[Sarvam Bulbul TTS]
    F -->|Audio bytes| B
    B -->|Transcript, response and audio| A
```

## Tech stack

- Python 3.14+
- [FastAPI](https://fastapi.tiangolo.com/) and WebSockets
- [Deepgram](https://deepgram.com/) for speech-to-text
- [LangChain](https://python.langchain.com/) for the conversational agent and Gmail tools
- [OpenRouter](https://openrouter.ai/) for the configured chat model
- [Sarvam AI](https://www.sarvam.ai/) for text-to-speech
- uv for dependency management
- Docker for containerisation

The currently configured chat model is set in `src/ai_voice_agent/config.py`. Change the `MODEL` constant there to use another model available through your OpenRouter account.

## Getting started

### Prerequisites

Install Python 3.14 or newer and uv. You will also need API credentials for the services you enable.

### 1. Clone and install

```bash
git clone https://github.com/Nayab-Gauhar/ai-voice-agent.git
cd ai-voice-agent
uv sync
```

### 2. Configure environment variables

Create a local environment file:

```bash
cp .env.example .env
```

Set the credentials used by the active speech and LLM pipeline:

```dotenv
DEEPGRAM_API_KEY=your_deepgram_api_key
SARVAM_API_KEY=your_sarvam_api_key
OPENROUTER_API_KEY=your_openrouter_api_key
```

The example environment file also contains `GEMINI_API_KEY` and `NGROK_URL` for experimentation. The current active agent is configured to use OpenRouter; its model is selected in `config.py`.

### 3. Configure Gmail access (optional)

To enable the Gmail tools:

1. Enable the Gmail API in a Google Cloud project.
2. Create OAuth client credentials for a desktop application.
3. Place the downloaded credentials file at `secrets/credentials.json`.
4. Start the application and complete the Google authorization flow when prompted.

The token is stored at `secrets/token.json` by the Gmail credential helper. Both files and the `secrets/` directory are excluded by the repository's `.gitignore`.

The integration requests the `gmail.readonly` scope and exposes these tools:

- `search_gmail`
- `get_gmail_message`
- `get_gmail_thread`

It cannot send, delete, or modify emails.

### 4. Run the application

```bash
uv run uvicorn ai_voice_agent.main:app --reload --host 0.0.0.0 --port 8000
```

Open [http://localhost:8000](http://localhost:8000), allow microphone access, and select **Start Microphone**. Use **Stop Microphone** to end the session.

Check the service health:

```bash
curl http://localhost:8000/health
```

Microphone access generally requires a secure browser context. localhost is supported for local development; when accessing the app from another device or host, use HTTPS.

## Run with Docker

Build the image:

```bash
docker build -t ai-voice-agent .
```

Run it with your environment file and mount the Gmail secrets directory:

```bash
docker run --rm \
  -p 8000:8000 \
  --env-file .env \
  -v "$PWD/secrets:/data" \
  ai-voice-agent
```

The Dockerfile uses `/data/credentials.json` and `/data/token.json` for Gmail credentials. Create the local `secrets/` directory before running the container if you plan to use Gmail.

## Project structure

```text
src/ai_voice_agent/
├── main.py                 # FastAPI routes and WebSocket audio pipeline
├── agent.py                # LLM agent and conversation memory
├── config.py               # Model, API keys and credential paths
├── integrations/
│   └── gmail_tools.py      # Read-only Gmail toolkit
├── speech/
│   ├── stt.py              # Deepgram WebSocket connection
│   └── tts.py              # Sarvam text-to-speech
└── web/
    ├── index.html          # Browser interface
    └── app.js              # Microphone capture and WebSocket client
```

## Current limitations

- The browser WebSocket interface is the active voice flow. Although Twilio and Vonage packages and exploratory scripts are present in the repository, telephone-call handling is not wired into the current FastAPI application.
- Conversation state uses an in-memory checkpointer. It is not persisted across server restarts.
- Gmail access is read-only; sending and modifying messages are intentionally unavailable.
- The browser interface is a minimal development UI. Add authentication, connection lifecycle handling, rate limiting, and deployment hardening before exposing the service publicly.

## Security

- Keep `.env`, Google OAuth credentials, and Gmail token files private. Never commit API keys or OAuth secrets.
- Restrict access to the server and protect the WebSocket endpoint before deploying it on a public network.
- Be clear with users when microphone audio is being captured and processed by external speech services.

## Author

**Nayab Gauhar**

- GitHub: [@Nayab-Gauhar](https://github.com/Nayab-Gauhar)
- Repository: [ai-voice-agent](https://github.com/Nayab-Gauhar/ai-voice-agent)
