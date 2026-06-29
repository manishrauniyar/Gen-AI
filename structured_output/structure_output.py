from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List,Optional
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv() 

from langchain_mistralai import ChatMistralAI
Model = ChatMistralAI(model='mistral-large-latest')

class movie(BaseModel):
    title : str
    release_year : Optional[int]
    genre : List[str]
    director : Optional[str]
    cast : List[str]
    rating : Optional[float]
    summary : str

parser = PydanticOutputParser(pydantic_object=movie)

prompt = ChatPromptTemplate([
    ('system', """
     Extract movies information the paragraph {format_instruction}"""),
     ('human',"{paragraph}")
])

para = input("Give your paragraph: ")
final_prompt = prompt.invoke(
    {"paragraph":para,
     "format_instruction":parser.get_format_instructions()}
)

res = Model.invoke(final_prompt)
print(res.content)



# ------------test demo---------------

# Title: Inception. Release Year: 2010. Genre: Action, Science Fiction, and Thriller. Director: Christopher Nolan. Cast: Leonardo DiCaprio, Joseph Gordon-Levitt, Elliot Page, Tom Hardy, Ken Watanabe, Cillian Murphy, Marion Cotillard, and Michael Caine. Rating: 8.8/10. Summary: Inception is a mind-bending science fiction thriller that follows Dom Cobb, a highly skilled thief who specializes in stealing secrets from people's subconscious through shared dreams. He is given a chance to clear his criminal record by performing the nearly impossible task of planting an idea into someone's mind instead of stealing one. As Cobb and his team journey through multiple layers of dreams, they face dangerous obstacles, emotional conflicts, and the challenge of distinguishing dreams from reality, leading to an intense and unforgettable cinematic experience.
