from openai import AsyncOpenAI


class AI:
  def __init__(self, api_key: str, base_url: str):
    self.__client = AsyncOpenAI(api_key=api_key, base_url=base_url)
    self.SYSTEM_PROMPT = ""

  async def generate_response(self, query: str) -> str:
    resp = await self.__client.responses.create(
      model="gpt-5-nano", instructions=self.SYSTEM_PROMPT, input=query
    )
    return resp.output_text

  def update_system_prompt(self, prompt: str):
    self.SYSTEM_PROMPT = prompt
