# Voice Transcription Tool

A background program that transcribes your voice to text at your cursor position using a global hotkey.

## Features

- **Global Hotkey**: Hold RIGHT COMMAND key to record (customizable)
- **Local Processing**: Uses OpenAI Whisper running locally (no internet required)
- **Instant Paste**: Automatically types transcribed text at cursor position
- **Works Anywhere**: System-wide hotkey works in any application

## Setup Instructions

### 1. Install Dependencies

First, make sure you have Python 3.8 or later installed. Then install the required packages:

```bash
pip3 install -r requirements.txt
```

**Note**: The first time you run the program, Whisper will download its model file (~140MB for base model).

### 2. Grant macOS Permissions

The program needs two permissions on macOS:

#### Accessibility Permission (for keyboard monitoring and text insertion)
1. Run the program once: `python3 voice_transcribe.py`
2. macOS will prompt you to grant Accessibility permission
3. Go to **System Settings > Privacy & Security > Accessibility**
4. Enable access for your Terminal or Python

#### Microphone Permission (for audio recording)
1. macOS will also prompt for Microphone access
2. Go to **System Settings > Privacy & Security > Microphone**
3. Enable access for your Terminal or Python

### 3. Run the Program

```bash
python3 voice_transcribe.py
```

The program will:
1. Load the Whisper model (takes ~10-30 seconds on first run)
2. Show "Voice Transcriber is running!"
3. Listen for the hotkey in the background

### 4. Use It

1. Click anywhere you want to type text (text editor, browser, etc.)
2. **Hold** the RIGHT COMMAND key
3. Speak while holding the key
4. **Release** the key when done speaking
5. Wait 1-3 seconds for transcription
6. Text will automatically appear at your cursor!

## Customization

### Change the Hotkey

Edit line 19 in `voice_transcribe.py`:

```python
# Current hotkey (Right Command)
HOTKEY = {keyboard.Key.cmd_r}

# Alternative options:
HOTKEY = {keyboard.Key.cmd}           # Left Command
HOTKEY = {keyboard.Key.ctrl}          # Control key
HOTKEY = {keyboard.Key.alt}           # Option/Alt key
HOTKEY = {keyboard.Key.f13}           # F13 (great if you have it)

# Combination (hold both keys):
HOTKEY = {keyboard.Key.ctrl, keyboard.Key.alt}
```

### Change Whisper Model

Edit line 22 in `voice_transcribe.py`:

```python
self.model = whisper.load_model("base")  # Current
```

Available models (larger = more accurate but slower):
- `tiny` - Fastest, least accurate (~40MB)
- `base` - Good balance (default, ~140MB)
- `small` - Better accuracy (~460MB)
- `medium` - High accuracy (~1.5GB)
- `large` - Best accuracy (~3GB)

## Running in the Background

### Option 1: Keep Terminal Open
Just run the program and minimize the terminal window.

### Option 2: Run as Background Process
```bash
nohup python3 voice_transcribe.py > /tmp/voice_transcribe.log 2>&1 &
```

To stop it later:
```bash
pkill -f voice_transcribe.py
```

## Requirements

- macOS 10.14 or later
- Python 3.8 or later
- Microphone access
- Accessibility access
- ~2GB free space for Whisper models

## How It Works

1. **Hotkey Detection**: Uses `pynput` to monitor keyboard globally
2. **Audio Recording**: Records microphone input with `sounddevice` at 16kHz
3. **Transcription**: Uses OpenAI's Whisper model running locally
4. **Text Insertion**: Copies text to clipboard and simulates Cmd+V paste

## Privacy

All processing happens locally on your machine:
- No internet connection required (after initial model download)
- Audio is never uploaded anywhere
- Temporary audio files are deleted immediately after transcription
- No telemetry or tracking

## License

MIT License - Feel free to modify and share!
