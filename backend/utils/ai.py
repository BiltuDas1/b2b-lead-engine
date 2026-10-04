import httpx


class AI:
  def __init__(self, api_key: str):
    self.__api_key = api_key
    self.SYSTEM_PROMPT = ""

  def generate_response(self, query: str) -> str:
    return ""
