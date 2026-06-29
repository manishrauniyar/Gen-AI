import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

from langchain_mistralai import ChatMistralAI
Model = ChatMistralAI(model='mistral-large-latest')


class movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str


parser = PydanticOutputParser(pydantic_object=movie)

prompt = ChatPromptTemplate([
    ('system', """
     Extract movies information the paragraph {format_instruction}"""),
    ('human', "{paragraph}")
])

st.title("Movie Information Extractor")

para = st.text_area("Give your paragraph")

if st.button("Extract"):
    final_prompt = prompt.invoke(
        {
            "paragraph": para,
            "format_instruction": parser.get_format_instructions()
        }
    )

    res = Model.invoke(final_prompt)
    st.write(res.content)