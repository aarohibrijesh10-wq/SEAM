
import asyncio
import edge_tts

voices = {
    "1_Andrew": "en-US-AndrewNeural",
    "2_Brian": "en-US-BrianNeural",
    "3_Aria": "en-US-AriaNeural",
    "4_Ryan": "en-GB-RyanNeural",
    "5_Sonia": "en-GB-SoniaNeural",
    "6_Prabhat": "en-IN-PrabhatNeural",
    "7_Neerja": "en-IN-NeerjaNeural"
}

sample = (
    "Hello. I am SEAM, your personal AI assistant. "
    "How can I help you today?"
)

async def main():
    for name, voice in voices.items():
        communicate = edge_tts.Communicate(
            sample,
            voice
        )

        filename = f"voice/{name}.mp3"
        await communicate.save(filename)

        print(f"Generated: {filename}")

asyncio.run(main())
