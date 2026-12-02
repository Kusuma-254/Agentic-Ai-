import os
import streamlit as st
from dotenv import load_dotenv
from agent import AutonomousAgent

load_dotenv()

st.set_page_config(
    page_title="Autonomous AI Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Autonomous AI Agent")

st.write(
    "Give the agent a goal. It can reason, select tools, "
    "inspect results, and work toward completion."
)

with st.sidebar:
    st.header("Settings")

    model = st.text_input(
        "Model",
        value=os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
    )

    max_steps = st.slider(
        "Maximum reasoning/tool rounds",
        1, 12, 8
    )

    st.caption("Powered by free local AI using Ollama.")

goal = st.text_area(
    "What should the agent accomplish?",
    placeholder="Example: Research three current trends in data analytics and create a short report with source links.",
    height=120
)

if st.button(
    "Run autonomous agent",
    type="primary",
    disabled=not goal.strip()
):
    try:
        with st.spinner("The agent is reasoning and working..."):

            agent = AutonomousAgent(
                model=model,
                max_steps=max_steps
            )

            result = agent.run(goal)

        st.subheader("Final result")
        st.markdown(result["final"])

        st.caption(
            f"Execution rounds: {result['steps']}"
        )

        with st.expander("Agent activity log", expanded=True):

            if result["trace"]:
                for item in result["trace"]:
                    st.markdown(
                        f"**Round {item['step']} · "
                        f"Tool: `{item['tool']}`**"
                    )

                    st.json({
                        "arguments": item["arguments"],
                        "result": item["result"]
                    })

            else:
                st.write(
                    "The agent completed the request "
                    "without calling an external tool."
                )

        st.info(
            "Reports created by the agent are saved "
            "in the outputs/ folder."
        )

    except Exception as exc:
        st.error(f"Something went wrong: {exc}")
        st.caption(
            "Check Ollama, model availability, "
            "internet connection and installed dependencies."
        )