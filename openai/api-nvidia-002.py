# https://build.nvidia.com/nvidia/nemotron-3.5-super-vl-120b-a12b
# python -m pip install openai

from openai import OpenAI
from pydantic import BaseModel

client = OpenAI(
  base_url = "https://integrate.api.nvidia.com/v1",
  api_key = "api_key", # https://build.nvidia.com/settings/api-keys
)

class CalendarEvent(BaseModel):
  name: str
  date: str

class CalendarEvents(BaseModel):
  events: list[CalendarEvent]
  year: str

response = client.responses.parse(
  model="nvidia/nemotron-3.5-super-vl-120b-a12b",
  input=[
    {"role": "system", "content": "Extract the event's information."},
      {
        "role": "user",
        "content": "Get Brazilian free days in 2026 and 2027.",
      },
    ],
  text_format=CalendarEvents,
)

print(response.output_parsed)
