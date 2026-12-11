# AI Engineering Assignment: Multi-Agent Iterative Drawing System

## 1. Assignment Overview

This assignment implements a multi-agent drawing system using Google's Agent Development Kit (ADK). Two AI agents collaborate iteratively to create and refine a digital painting:

- **Sakuko (Painter):** Creates and refines the painting using drawing tools.
- **Shiori (Critic):** Examines the rendered image, evaluates its visual quality, and provides actionable feedback.

The system repeats this process until the Critic decides that the painting is complete or the maximum number of iterations is reached.

## 2. Assignment Implementation

### 2.1 Drawing Subject

The chosen subject is a Japanese spring landscape featuring:

- Mount Fuji
- A traditional Shinto shrine
- A vermilion Torii gate
- Sakura cherry blossom trees
- A reflective pond
- A stone pathway

The subject was selected to provide a variety of objects, shapes, architectural details, and natural elements for the agents to create and evaluate.

### 2.2 Agent Responsibilities

**Sakuko – Painter**

Sakuko is responsible for generating the painting. It interprets the initial subject description and the Critic's feedback, then uses the available drawing tools to create or refine the image.

**Shiori – Critic**

Shiori evaluates the actual rendered painting, considering composition, visual balance, object placement, colours, contrast, details, and overall quality. It provides specific suggestions for the Painter's next iteration and can decide when the painting is sufficiently complete.

## 3. System Architecture and Orchestration

The system uses ADK's built-in orchestration agents rather than manually managing the iteration loop in Python.

- **SequentialAgent:** Coordinates each iteration by running the Painter first and the Critic second. This ensures that the Critic evaluates the image produced by the Painter in the same round.
- **LoopAgent:** Repeats the sequential workflow, allowing the two agents to collaborate across multiple iterations. The maximum number of iterations is set to 30.
- **exit_loop:** Allows the Critic to terminate the loop when it considers the painting complete.

This structure separates the responsibilities of the individual agents from the orchestration logic and uses ADK-native workflow components to manage their collaboration.

## 4. Drawing Tools and Canvas

The drawing environment is implemented using Pillow with a **200 × 200 pixel canvas**.

The Painter has access to 10 drawing tools for creating and modifying visual elements. These tools provide the operations needed to construct the landscape, including its shapes, objects, and details.

The canvas is shared through the drawing workflow so that the agents can work on and evaluate the same rendered image.

## 5. Multimodal Visual Evaluation

An important requirement of this assignment is that the Critic must evaluate the actual image rather than rely only on a textual description of the painting.

The implementation uses ADK's `before_model_callback` to provide the rendered canvas image to the Critic before its model call. The image is passed as a multimodal input using `google.genai.types.Part` and `inline_data`.

This enables Shiori to inspect the visual output directly and provide feedback based on what is actually present in the painting.

## 6. Iterative Generation and Output

Each iteration follows this sequence:

1. Sakuko draws or refines the current painting.
2. The rendered image is saved.
3. Shiori receives and evaluates the actual image.
4. Shiori provides feedback or decides to stop the workflow.
5. If the workflow continues, the next iteration begins.

Each completed round is saved as a numbered PNG image in the `paintings/` directory, following the naming format:

```text
round_001.png
round_002.png
round_003.png
...
```

The implementation maintains the iteration number through session state. After saving an image, the canvas is cleared for the next iteration so that the next painting can be generated independently.

## 7. Installation and Configuration

### Requirements

- Python 3.11 or newer
- University of Oulu network access or VPN
- A valid Lehmus AI API key

Install the pinned dependencies:

```bash
pip install -r requirements.txt
```

The assignment uses the following dependency versions:

```text
google-adk==2.14.1
litellm==1.109.1
```

### Model Configuration

The agents use the Gemma 4 31B model hosted through the University of Oulu's Lehmus AI service. The endpoint is OpenAI-compatible and is accessed through ADK's LiteLLM integration.

Configure the API key as an environment variable:

```bash
LEHMUS_API_KEY=your_api_key
```

Do not commit API keys or other credentials to the public repository.

The Lehmus AI endpoint is accessible only through the University network or VPN.

## 8. Running the Assignment

1. Clone the repository:

```bash
git clone <repository-url>
cd <repository-directory>
```

2. Create and activate a Python virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Configure the `LEHMUS_API_KEY` environment variable.

5. Connect to the University of Oulu network or VPN.

6. Start the ADK agent:

```bash
adk run <agent-package>
```

Replace `<agent-package>` with the actual ADK agent package name in the repository.

## 9. Testing

The assignment includes separate test code to verify the implementation independently of the complete agent workflow.

The tests cover the relevant components of the drawing system, including the canvas, drawing operations, image rendering, and agent workflow.

Test code is kept separate from the main `painting_judge` implementation package to make the repository structure clearer and to distinguish implementation code from verification code.

Run the tests using the test command documented in the repository.

## 10. Results and Observations

The generated PNG images provide a record of the painting at each iteration. They can be used to examine how the drawing changes in response to the Critic's feedback.

The conversation log preserves the interaction between Sakuko and Shiori, including the Critic's evaluations and the Painter's subsequent refinements.

Together, the saved images and conversation log provide evidence of the iterative drawing process and the agents' collaboration.

## 11. Design Decisions and Limitations

- **Separate agent responsibilities:** The Painter focuses on image generation, while the Critic focuses on visual evaluation. This separation makes the workflow easier to understand and maintain.
- **ADK-native orchestration:** `SequentialAgent` and `LoopAgent` manage the collaboration without a manually implemented Python iteration loop.
- **Multimodal evaluation:** Passing the actual rendered image to the Critic enables visual feedback instead of relying exclusively on textual descriptions.
- **Pillow canvas:** Pillow provides a lightweight way to create and manipulate the digital canvas.
- **Iteration limit:** A maximum of 30 rounds prevents the workflow from running indefinitely.
- **Image resolution:** The 200 × 200 canvas is intentionally small, which limits the level of visual detail that can be represented.

## 12. Assignment Deliverables

The repository includes:

- **Source code:** The implementation of the Painter, Critic, drawing tools, canvas, and ADK orchestration.
- **Test code:** Separate tests for verifying the implementation.
- **Generated images:** Numbered PNG images showing the output of each iteration.
- **Conversation log:** The full interaction history between the Painter and Critic agents.
- **Documentation:** This README, including the implementation approach, design decisions, setup instructions, and observations.
