from ai_voice_agent.config import settings
from sarvamai import SarvamAI


client = SarvamAI(
    api_subscription_key=settings.SARVAM_API_KEY
)


def text_to_speech(text: str) -> bytes:
    chunks = client.text_to_speech.convert_stream(
        text=text,
        model="bulbul:v4-flash",
        language_code="en-IN",
        speaker="simran_en_customer",
        output_audio_codec="mp3",
    )

    return b"".join(chunks)