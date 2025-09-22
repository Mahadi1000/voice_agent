# AI Voice Agent

An intelligent voice agent built with Python that can listen to your speech, process it using OpenAI's GPT models, and respond back with synthesized speech.

## Features

- **Speech-to-Text**: Converts your voice input to text using Google's Speech Recognition API
- **AI Processing**: Uses OpenAI's GPT-4o-mini model to generate intelligent responses
- **Text-to-Speech**: Converts AI responses back to speech using OpenAI's TTS API
- **Real-time Conversation**: Maintains conversation context for natural dialogue
- **Error Handling**: Robust error handling for audio processing and API calls

## Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Microphone access
- Internet connection (for Google Speech Recognition and OpenAI APIs)

## Installation

1. **Clone or download this project**

2. **Install Python dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your environment variables**:

   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Edit `.env` and add your OpenAI API key:
     ```
     OPENAI_API_KEY=your_actual_openai_api_key_here
     ```

4. **Install system dependencies** (if needed):

   **On Windows**:

   - PyAudio should install automatically with pip

   **On macOS**:

   ```bash
   brew install portaudio
   pip install pyaudio
   ```

   **On Linux**:

   ```bash
   sudo apt-get install python3-pyaudio
   # or
   sudo apt-get install portaudio19-dev python3-dev
   pip install pyaudio
   ```

## Usage

1. **Run the voice agent**:

   ```bash
   python main.py
   ```

2. **Start talking**:

   - The agent will start listening automatically
   - Speak clearly into your microphone
   - Wait for the AI response
   - Continue the conversation naturally

3. **Stop the agent**:
   - Press `Ctrl+C` to stop the voice agent

## Configuration

You can customize the voice agent by modifying these parameters in `main.py`:

- **TTS Voice**: Change the `voice` parameter in the `tts()` function (options: alloy, echo, fable, onyx, nova, shimmer)
- **AI Model**: Change the `model` parameter in the chat completion call
- **System Prompt**: Modify the `SYSTEM_PROMPT` to change the agent's personality and behavior
- **Audio Settings**: Adjust `pause_threshold` and timeout values for better microphone handling

## Troubleshooting

### Common Issues

1. **Microphone not working**:

   - Check if your microphone is properly connected and recognized by your system
   - Try adjusting the `pause_threshold` value in `main.py`

2. **PyAudio installation issues**:

   - On Windows: Try installing Visual C++ Build Tools
   - On macOS: Install portaudio with Homebrew first
   - On Linux: Install development packages for portaudio

3. **Google Speech Recognition errors**:

   - Check your internet connection
   - The service has usage limits for free tier

4. **OpenAI API errors**:
   - Verify your API key is correct in the `.env` file
   - Check your OpenAI account has sufficient credits
   - Ensure your API key has the necessary permissions

### Audio Quality Tips

- Use a good quality microphone for better speech recognition
- Speak clearly and at a normal pace
- Minimize background noise
- Adjust the `pause_threshold` if the agent cuts you off or waits too long

## API Usage and Costs

This voice agent uses several APIs:

- **OpenAI GPT-4o-mini**: For generating responses (~$0.15/1M input tokens)
- **OpenAI TTS**: For speech synthesis (~$15.00/1M characters)
- **Google Speech Recognition**: Free tier available with limits

Monitor your usage to avoid unexpected costs.

## License

This project is open source and available under the MIT License.
