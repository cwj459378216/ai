import os

from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
    model="GLM-5.2",
    api_key=os.environ["GLM_API_KEY"],
    base_url="https://api.scnet.cn/api/llm/v1"
)


result = llm.invoke(
    "你好，请介绍一下你自己"
)


print(result.content)