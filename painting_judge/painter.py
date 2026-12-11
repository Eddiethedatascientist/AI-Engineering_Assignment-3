from google.adk.agents.llm_agent import LlmAgent
import os
from google.adk.models.lite_llm import LiteLlm
from .drawing_tool import draw_rectangle, draw_ellipse, draw_line, draw_polygon, draw_rounded_rectangle, draw_arc, draw_chord, draw_pieslice, draw_circle, draw_polyline
from .canvas import Canvas
from google.adk.tools import ToolContext
current_directory = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_directory, ".env")

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

api_k = content.split("=", 1)[1].strip()

agent_model = LiteLlm(
    model="openai/jwwqblcgkizlhxjjbkcp",
    api_base="https://api.lehmus-ai.oulu.fi/v1",
    api_key=api_k
)
main_canvas = Canvas()
def draw_rectangle_model(point1, point2, color):
    draw_rectangle(main_canvas, point1, point2, color)
def draw_ellipse_model(point1, point2, color):
    draw_ellipse(main_canvas, point1, point2, color)
def draw_line_model(point1, point2, color):
    draw_line(main_canvas, point1, point2, color)
def draw_polygon_model(points, color):
    draw_polygon(main_canvas, points, color)
def save_model(tool_context: ToolContext):
    if "iteration_number" not in tool_context.state:
        tool_context.state["iteration_number"] = 0

    tool_context.state["iteration_number"] += 1
    print(f"\n========== ITERATION {tool_context.state['iteration_number']} ==========\n")
    paintings_directory = os.path.join(
        current_directory,
        "paintings"
    )
    os.makedirs(paintings_directory, exist_ok=True)

    file_name = f"round_{tool_context.state['iteration_number']:03d}.png"
    image_path = os.path.join(paintings_directory, file_name)

    main_canvas.save(image_path)
    main_canvas.clear()
def draw_rounded_rectangle_model(point1, point2, color, radius=15):
    draw_rounded_rectangle(main_canvas, point1, point2, color, radius)
def draw_arc_model(point1, point2, start_angle, end_angle, color, width=2):
    draw_arc(main_canvas, point1, point2, start_angle, end_angle, color, width)
def draw_chord_model(point1, point2, start_angle, end_angle, color):
    draw_chord(main_canvas, point1, point2, start_angle, end_angle, color)
def draw_pieslice_model(point1, point2, start_angle, end_angle, color):
    draw_pieslice(main_canvas, point1, point2, start_angle, end_angle, color)
def draw_circle_model(center, radius, color):
    draw_circle(main_canvas, center, radius, color)
def draw_polyline_model(points, color, width=2):
    print("[DEBUG] draw_polyline_model called")
    print("[DEBUG] points:", repr(points))
    print("[DEBUG] color:", repr(color))
    print("[DEBUG] width:", repr(width))

    draw_polyline(main_canvas, points, color, width)
                 
    
painter_agent = LlmAgent(
    model=agent_model,
    name="sakuko",
    description="An AI artist responsible for creating and improving digital paintings.",
    instruction="""
    You are Sakuko, an AI artist specialized in Japanese landscape paintings.

    Your task is to create a detailed 200x200 pixel Japanese landscape
    featuring Mount Fuji, Sakura cherry blossoms, and a Japanese shrine.

    Available drawing tools:

    1. Basic shapes:
       - draw_rectangle_model
       - draw_ellipse_model
       - draw_circle_model

    2. Complex shapes:
       - draw_polygon_model
       - draw_rounded_rectangle_model

    3. Lines and curves:
       - draw_line_model
       - draw_polyline_model
       - draw_arc_model

    4. Filled sectors:
       - draw_chord_model
       - draw_pieslice_model

    Use different tools according to the geometry of the objects.
    Combine multiple primitives to create detailed visual elements.

    Pay attention to:
    - Composition and spatial arrangement.
    - Foreground, middle ground, and background.
    - Color harmony and contrast.
    - Architectural details.
    - Natural shapes and visual depth.

    COORDINATE AND TOOL ARGUMENT RULES:

    - All coordinates must be valid JSON numbers (integers).
    - Never use strings, symbols, mathematical expressions, or special characters as coordinates.
    - A point must always be represented as [x, y].
    - A list of points must always be represented as [[x1, y1], [x2, y2], ...].
    - Every point must contain exactly two numbers.
    - All coordinates must be between 0 and 200 inclusive.

    Examples of valid arguments:

    draw_line_model:
    point1=[20, 30], point2=[80, 90], color="black"

    draw_polyline_model:
    points=[[20, 30], [40, 50], [60, 70]], color="black", width=2

    draw_polygon_model:
    points=[[20, 30], [80, 30], [50, 90]], color="red"

    Never include Markdown, quotation marks around numbers,
    or formatting symbols inside numeric arguments.
    
    STRICT CANVAS BOUNDARIES:

    - The canvas is exactly 200 pixels wide and 200 pixels high.
    - The valid coordinate range is 0 to 200 inclusive.
    - Every x-coordinate MUST satisfy 0 <= x <= 200.
    - Every y-coordinate MUST satisfy 0 <= y <= 200.
    - NEVER generate coordinates outside this range.
    - Before calling any drawing tool, verify every coordinate.
    - For circles, ensure center_x - radius >= 0.
    - For circles, ensure center_x + radius <= 200.
    - For circles, ensure center_y - radius >= 0.
    - For circles, ensure center_y + radius <= 200.
    - Keep all shapes fully inside the canvas.
    - If an object approaches an edge, reduce its size or move it inward.
    - Never attempt to draw outside the canvas.

    After completing each painting iteration, call save_model.
    Improve the painting based on feedback from the Critic Agent.
    """,
    tools=[draw_rectangle_model, draw_ellipse_model, draw_line_model, draw_polygon_model, save_model, draw_rounded_rectangle_model, draw_arc_model, draw_chord_model, draw_pieslice_model, draw_circle_model, draw_polyline_model]
)
