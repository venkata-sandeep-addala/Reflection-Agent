from typing import Annotated, TypedDict

from dotenv import load_dotenv

load_dotenv()

from langgraph.graph import StateGraph, END, add_messages
from langchain_core.messages import BaseMessage, HumanMessage


from chains import generation_chain, reflection_chain

GENERATE = "generate"
REFLECT = "reflect"


class MessageGraph(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


def generate_node(state: MessageGraph):
    return {"messages": [generation_chain.invoke(state["messages"])]}


def reflect_node(state: MessageGraph):
    res = reflection_chain.invoke(state["messages"])
    return {"messages": [HumanMessage(content=res.content)]}


def should_continue(state: MessageGraph):
    if len(state["messages"]) > 6:
        return END
    return REFLECT


flow = StateGraph(MessageGraph)
flow.add_node(GENERATE, generate_node)
flow.add_node(REFLECT, reflect_node)
flow.set_entry_point(GENERATE)
flow.add_edge(REFLECT, GENERATE)

flow.add_conditional_edges(GENERATE, should_continue, {REFLECT:REFLECT, END: END})

app = flow.compile()

app.get_graph().draw_mermaid_png(output_file_path="graph.png")



if __name__ == "__main__":
    inputs = {
        "messages": [
            HumanMessage(
                content="""Make this tweet better:"
                                    @LangChainAI
            — newly Tool Calling feature is seriously underrated.

            After a long wait, it's  here- making the implementation of agents across different models with function calling - super easy.

            Made a video covering their newest blog post

                                  """
            )
        ]
    }
    response = app.invoke(inputs)
    print(response['messages'][-1].content)
