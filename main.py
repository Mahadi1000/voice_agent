import asyncio

from dotenv import load_dotenv

import speech_recognition as sr
from openai import OpenAI
from openai.helpers import LocalAudioPlayer

from openai import AsyncOpenAI

load_dotenv()

client = OpenAI()
async_client = AsyncOpenAI()

async def tts(speech: str):
    async with async_client.audio.speech.with_streaming_response.create(
        model="tts-1",
        voice="nova",
        input=speech,
        response_format="pcm",
    ) as response:
        await LocalAudioPlayer().play(response)
        

def main():
    r = sr.Recognizer() # Speech to Text

    with sr.Microphone() as source: # Mic Access
        r.adjust_for_ambient_noise(source)
        r.pause_threshold = 2

        SYSTEM_PROMPT = f"""
                You're an expert voice agent. You are given the transcript of what
                user has said using voice.
                You need to output as if you are an voice agent and whatever you speak
                will be converted back to audio using AI and played back to user.
                Keep your responses conversational, helpful, and concise.
            """

        messages = [
            { "role": "system", "content": SYSTEM_PROMPT },
        ]

        print("Voice Agent Started! Say something...")
        
        while True:
            try:
                print("\nListening... Speak something:")
                audio = r.listen(source, timeout=1, phrase_time_limit=5)

                print("Processing Audio... (STT)")
                stt = r.recognize_google(audio)

                print(f"You Said: {stt}")

                messages.append({ "role": "user", "content": stt })

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=messages
                )

                ai_response = response.choices[0].message.content
                print(f"AI Response: {ai_response}")
                
                messages.append({ "role": "assistant", "content": ai_response })
                
                # Keep conversation history manageable (last 10 exchanges)
                if len(messages) > 21:  # 1 system + 10 user + 10 assistant
                    messages = [messages[0]] + messages[-20:]

                asyncio.run(tts(speech=ai_response))

            except sr.WaitTimeoutError:
                pass
            except sr.UnknownValueError:
                print("Could not understand audio, please speak again.")
            except sr.RequestError as e:
                print(f"Could not request results from Google Speech Recognition service; {e}")
            except KeyboardInterrupt:
                print("\nVoice Agent stopped.")
                break
            except Exception as e:
                print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
