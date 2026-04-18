from agno.agent import Agent
from agno.tools.youtube import YouTubeTools
from agno.models.groq import Groq
from dotenv import load_dotenv
load_dotenv()
agent = Agent(
    name = "YouTube Agent",
    model = Groq(id = "qwen/qwen3-32b") ,

    tools=[YouTubeTools()],
    description="You are a YouTube agent. Obtain the captions of a YouTube video and answer questions.",
    instructions=[
        "Always start by fetching the captions/transcript of the video using the available tools.",
        "Structure your summary in the following format:",
        "  1. **Video Overview** — One paragraph describing what the video is about and who it is for.",
        "  2. **Key Points** — Bullet list of the most important ideas, facts, or arguments covered.",
        "  3. **Main Takeaways** — 2-3 actionable or memorable insights the viewer should remember.",
        "  4. **Notable Quotes** — 1-3 impactful quotes or statements from the video (if present in captions).",
        "  5. **Conclusion** — One sentence wrapping up the overall message of the video.",
        "Keep the summary concise but comprehensive — do not leave out important topics.",
        "If the video is a tutorial or how-to, include the steps covered.",
        "If the video is a discussion or interview, mention the speakers and their perspectives.",
        "Always respond in clean markdown format.",
    ],
)

if __name__ == "__main__":
    agent.print_response("Summarize this video https://youtu.be/WuP-4ujuuyI?si=RfFVQq-zgPCJI8gX", markdown=True)