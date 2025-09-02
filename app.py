import streamlit as st
from agent.weather_agent import weather_agent

st.title("🌦️ Weather Agent (LangGraph + HuggingFace)")


# Keep history inside LangGraph memory (MemorySaver)
# if "checkpoint" not in st.session_state:
#     st.session_state["checkpoint"] = memory

query = st.text_input("Ask about the weather:")
if query:
    inputs = {"messages": [("user", query)]}
    result = weather_agent.invoke(inputs)
    reply = result["messages"][-1].content
    st.markdown(f"Agent:{reply}", unsafe_allow_html=False)
    # state = weather_agent.invoke(
    #     {"messages":[("user", query)]}
    # )
    # reply = state["message"][-1].content
    # st.markdown(f"Agent:{reply}", unsafe_allow_html=False)

#
# if query:
#     # Send user query to agent with checkpoint (memory)
#     state = weather_agent.invoke(
#         {"messages": [("user", query)]},
#         config={"checkpoint": st.session_state["checkpoint"]},
#     )
#
#     reply = state["messages"][-1].content
#
#     st.markdown(f"Agent:{reply}", unsafe_allow_html=False)
#
#     with st.expander("Conversation Memory"):
#         st.json(state["messages"])
