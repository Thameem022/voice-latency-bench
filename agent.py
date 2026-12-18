from dotenv import load_dotenv
from livekit import agents
from livekit.agents import Agent, AgentServer, AgentSession
from livekit.plugins import openai
from openai.types.realtime.realtime_audio_input_turn_detection import ServerVad

load_dotenv()

server = AgentServer()


@server.rtc_session()
async def entrypoint(ctx: agents.JobContext):
    session = AgentSession(
        llm=openai.realtime.RealtimeModel(
            turn_detection=ServerVad(
                type="server_vad",
                silence_duration_ms=500,
                threshold=0.5,
                prefix_padding_ms=300,
                create_response=True,
                interrupt_response=True,
            )
        )
    )
    await session.start(
        room=ctx.room,
        agent=Agent(instructions="Answer in one sentence."),
    )
    # No greeting: the caller always speaks first (keeps turn counting aligned).


if __name__ == "__main__":
    agents.cli.run_app(server)
