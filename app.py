"""
app.py
Production-ready Streamlit frontend interacting with the asynchronous AutoGen pipeline.
Renders all agent outputs and final logs onto the webpage UI.
"""
import streamlit as st
import asyncio
from pipeline import run_autonomous_pipeline

# Configure the web page layout
st.set_page_config(page_title="Multi-Agent Software Factory", layout="wide")
st.title("🤖 Autonomous Multi-Agent AI Ecosystem")
st.caption("Powered by Microsoft AutoGen v0.4 & Local Llama3")

# User Input Layout
user_query = st.text_area(
    "What application would you like my team of agents to design, review, test, and deploy?",
    placeholder="e.g., Build a fast URL shortener with an in-memory expiration cache using Python."
)

if st.button("Generate Enterprise Codebase", type="primary"):
    if not user_query.strip():
        st.warning("Please enter a valid prompt first!")
    else:
        st.info("🚀 System initialized. Spinning up agents (Requirements, Coding, Review, QA, DevOps)...")
        
        with st.spinner("Agents are actively collaborating... Results will appear below momentarily."):
            try:
                # 1. Run the pipeline and grab the resulting transaction state history
                task_state = asyncio.run(run_autonomous_pipeline(user_query))
                
                st.subheader("💬 Team Collaboration Workspace Log")
                st.write("---")
                
                # 2. Loop through all messages generated during the conversation and display them in the UI
                for msg in task_state.messages:
                    # Dynamically adjust styling layout depending on who sent the message
                    with st.chat_message(name=msg.source, avatar="🤖" if msg.source != "user" else "👤"):
                        st.markdown(f"**{msg.source}**")
                        st.write(msg.content)
                
                # 3. Determine the final status and print the corresponding UI block
                st.write("---")
                st.subheader("📋 Final Pipeline Status Evaluation")
                
                last_message = task_state.messages[-1].content.lower() if task_state.messages else ""
                
                if "system deployment checklist" in last_message:
                    st.success("🎉 SUCCESS: Here is the code, there are no issues!")
                else:
                    st.warning("⚠️ MAX ITERATIONS REACHED: Here is the code, these are the issues remaining to fix.")
                    st.caption("Please review the feedback from the Review and Test agents above to check outstanding errors.")
                    
            except Exception as e:
                st.error(f"Pipeline execution halted: {e}")