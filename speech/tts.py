import asyncio
import edge_tts


async def generate(text, output):

    communicate = edge_tts.Communicate(
        text=text,
        voice="id-ID-ArdiNeural"
    )

    await communicate.save(output)


def text_to_speech(
    text,
    output
):
    asyncio.run(
        generate(
            text,
            output
        )
    )