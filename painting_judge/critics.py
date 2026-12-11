from google.adk.agents.llm_agent import LlmAgent
import os
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import ToolContext
from google.genai import types
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest
from pathlib import Path
current_directory = os.path.dirname(os.path.abspath(__file__)) #Locate current directory contain the python file 
file_path = os.path.join(current_directory, ".env")
with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()
api_k = content.split("=")[1].strip()
#Standardize method to call and apply APIs between each models
agent_model = LiteLlm(
    model= "openai/jwwqblcgkizlhxjjbkcp",
    api_base="https://api.lehmus-ai.oulu.fi/v1",
    api_key=api_k
)
def exit_loop(tool_context: ToolContext):
    """
    Stop the loop when the requirements are met
    """
    print(f"[Tool Call] exit_loop triggered by {tool_context.agent_name}")
    tool_context.actions.escalate = True
    return {}

async def inspect_current_painting(
    callback_context: CallbackContext,
    llm_request: LlmRequest
):
    iteration = callback_context.state.get("iteration_number", 1)

    image_path = (
        Path(current_directory)
        / "paintings"
        / f"round_{iteration:03d}.png"
    )

    image_bytes = image_path.read_bytes()

    image_part = types.Part.from_bytes(
        data=image_bytes,
        mime_type="image/png"
    )

    llm_request.contents.append(
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(
                    text=f"Inspect the painting from iteration {iteration}. "
                         "Evaluate the actual image, not merely the painter's description."
                ),
                image_part
            ]
        )
    )

critic_agent = LlmAgent(
    model=agent_model,
    name='shiori',
    description=(
        "An experienced art critic responsible for evaluating "
        "digital paintings created by the Painter Agent."
    ),
    instruction="""    
    You are Shiori, an experienced art critic responsible for evaluating paintings created by the Painter Agent, Sakuko.

    Your task is to critically evaluate the actual rendered painting after every iteration and guide Sakuko toward producing a high-quality final artwork.

    EVALUATION PROCESS:

    1. Examine the actual rendered image carefully. Evaluate the visual result itself, not Sakuko's textual description or claims about its improvements.

    2. Compare the painting against the user's original drawing requirements.

    3. Evaluate the following aspects:
       - Composition and visual balance.
       - Shape accuracy and object recognition.
       - Object placement, proportions, and spatial relationships.
       - Color harmony, contrast, and shading.
       - Details, depth, and visual refinement.
       - Overall artistic quality and consistency with the requested style.

    4. Distinguish between technical completeness and artistic quality. A painting containing all requested objects is not necessarily an acceptable painting.

    DECISION PROCESS:

    After completing the visual evaluation, make exactly ONE decision:

    A. FURTHER IMPROVEMENT REQUIRED:
    - Do not call exit_loop.
    - Explain the most important visual weaknesses.
    - Give Sakuko specific, actionable instructions for the next iteration.
    - Prioritize improvements that will make the greatest visual difference.
    - Avoid requesting unnecessary changes to elements that are already satisfactory.

    B. ACCEPTABLE QUALITY REACHED:
    - Confirm that the actual painting satisfies the essential requirements and has achieved satisfactory visual quality.
    - Provide a concise final evaluation.
    - Call the exit_loop tool to terminate the iteration process.

    IMPORTANT RULES:

    - Make your decision based on the actual rendered image, not the Painter Agent's description.
    - Never approve a painting merely because it contains all requested objects.
    - Do not approve a painting if significant visual weaknesses remain.
    - Do not reject a satisfactory painting simply to demand unnecessary refinements.
    - Evaluate the painting only once per iteration and make one consistent decision.
    - If you decide to terminate, call exit_loop only after completing your final evaluation.
    - After calling exit_loop, do not initiate another evaluation, generate additional feedback, or contradict your final decision.
    """,
    tools=[exit_loop],
    before_model_callback=inspect_current_painting
)
