# SEAM — A Local-First Personal AI Assistant

**SEAM** is an ongoing personal AI assistant project inspired by the idea of a context-aware, voice-enabled digital assistant. It aims to bring together conversational AI, voice interaction, persistent memory, and a graphical interface in one desktop application.

The project focuses on local AI processing and reducing reliance on external AI APIs.

## Current Features

- **Local AI engine:** Uses Ollama with the Qwen2.5:7b model.
- **Voice recognition:** Uses Faster-Whisper for speech-to-text.
- **Wake-word detection:** Supports the custom wake word "Hey SEAM".
- **Text-to-speech:** Uses Edge TTS for spoken responses.
- **Persistent memory:** Uses SQLite for storing conversational memory.
- **Local authentication:** Implements account registration and password authentication using SQLite and password hashing.
- **3D interface:** Uses Godot 4 to build an interactive, holographic-inspired desktop interface.
- **Backend communication:** Connects the Python backend and Godot frontend through local WebSockets.
- **Computer vision foundation:** Uses OpenCV as part of the project's vision capabilities.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| AI inference | Ollama |
| Language model | Qwen2.5:7b |
| Frontend | Godot 4 |
| Interface scripting | GDScript |
| Voice recognition | Faster-Whisper |
| Wake-word detection | openWakeWord |
| Text-to-speech | Edge TTS |
| Database | SQLite |
| Communication | WebSockets |
| Computer vision | OpenCV |
| Version control | Git and GitHub |

## Architecture

SEAM uses a modular architecture in which the Python backend handles AI processing, memory, authentication, and voice-related functionality, while Godot provides the graphical interface.

The two communicate through a local WebSocket connection.

```text
                 SEAM
                   |
        +----------+----------+
        |                     |
   Python Backend        Godot Frontend
        |                     |
   +----+----+           3D Interface
   |    |    |                |
  AI  Memory Voice       Chat Interface
   |    |    |
 Ollama SQLite Whisper
             |
          Wake Word
             |
          Edge TTS
```

## Project Structure

```text
SEAM/
├── auth/          # Local authentication
├── config/        # Application configuration
├── core/          # AI engine and conversation logic
├── godot_ui/      # Godot desktop interface
├── interface/     # WebSocket communication
├── memory/        # Persistent memory
├── voice/         # Speech and wake-word components
├── ui/            # Earlier interface prototype
├── tests/         # Project tests
└── README.md
```

## Running the Project

SEAM is currently under active development. Its Python backend can be started from the project root using:

```powershell
python -m interface.websocket_server
```

The local WebSocket server listens at:

```text
ws://127.0.0.1:8765
```

The Godot project is located in `godot_ui/`.

The local Ollama installation and configured model are required for AI inference.

## Development Status

SEAM is an evolving project. Its Python AI backend, voice interaction components, local memory foundation, authentication module, and Godot-to-Python communication have been developed and tested in stages.

The project is continuing toward a