#  A simple ai where you can enter the title of your music or book and it will chcek if there are already the same works with that title. if it finds one, it should return the details of it in structured ouptut

from openai import OpenAI
from pydantic import BaseModel

client = OpenAI()

class WorkInfo(BaseModel):
   title: str
   author: str
   industry: list[str]
   year_of_release: int

title = input("Please enter the title of your work: ")

response = client.responses.parse(
   model="gpt-4o-mini",
   instructions="You are a helpful assistant that checks for existing works with the same title. If a work with the same title exists, provide details about it in a structured JSON format including the title, author, industry (music, book, etc.), and year of release.",
   input=[
      {
         "role": "user",
         "content": [
            {
               "type": "input_text",
               "text": title
            }
         ]
      }
   ],
   text_format=WorkInfo,
)

work_info = response.output_parsed
if work_info:
   print(f"A work with the title '{title}' already exists:")
   print(work_info)
else:
    print(f"No existing works found with the title '{title}'. You can proceed with your creation!")