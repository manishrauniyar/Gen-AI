from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

load_dotenv()
llm = init_chat_model(
    model="google_genai:gemini-2.5-flash-lite"
)
res = llm.invoke("hay what is your name")
print(res.content)