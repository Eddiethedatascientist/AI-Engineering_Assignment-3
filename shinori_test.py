print("SCRIPT STARTED")
print(__file__)
from painting_judge.critics import critic_agent
from painting_judge.painter import painter_agent
#Shinori need session to record the current conversation
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from pathlib import Path
from google.genai import types
import asyncio
session_service = InMemorySessionService()
runner_critic = Runner(agent=critic_agent, app_name="shinori_test", session_service=session_service)
runner_painter = Runner(agent=painter_agent, app_name="shinori_test", session_service=session_service)
async def main():
    print("Starting Shiori evaluation...")
    critic_session = await session_service.create_session(
        app_name="shinori_test",
        user_id="eddie"
    )
    painter_session = await session_service.create_session(
        app_name="shinori_test",
        user_id="eddie"
    )
    image_bytes = Path("fuji_landscape_improved.png").read_bytes()
    message = types.Content( #Type content: message sent to agent
        role="user",
        parts=[ #parts of the message
            types.Part.from_text( #Text in message to ask Shinori to evaluate
                text="Please evaluate Sakuko's painting. "
                 "Describe its strengths, weaknesses, "
                 "and suggest improvements to best represent the Japanese scene."
            ),
            types.Part.from_bytes( #Image data
                data=image_bytes,
                mime_type="image/png"
            )
        ]
    
    )
    critic_feedback = ""
    async for event in runner_critic.run_async(
        user_id="eddie",
        session_id=critic_session.id,
        new_message=message
    
    ):
        if event.content:
            for part in event.content.parts:
                if part.text:
                    print(f"{event.author}: {part.text}")
                    critic_feedback += part.text
    
    painter_message = types.Content(
        role="user",
        parts = [
            types.Part.from_text(
                text=critic_feedback
            )
        ]
    )
    
    async for event in runner_painter.run_async(
        user_id="eddie",
        session_id=painter_session.id,
        new_message=painter_message
    ):
        if event.content:
            for part in event.content.parts:
                if part.text:
                    print(f"{event.author}: {part.text}")
if __name__ == "__main__":
    asyncio.run(main())
    