import streamlit as st
from dotenv import load_dotenv
from typing import Literal
from pydantic import BaseModel, Field

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

class InputCheck(BaseModel):
    input_check: Literal['yes', 'no'] = Field(
        description="Whether the input is related to a recipe or not"
    )

class Recipe(BaseModel):
    Recipe_Name: str
    Ingredients: str
    Steps: str
    Cooking_Time: str
    Difficulty_Level: Literal['Easy', 'Medium', 'Hard']
    Nutrition_Facts: str

st.set_page_config(
    page_title="CookSense",
    page_icon="",
    layout="centered"
)

st.title("Multi-Model Recipe Bot")
st.caption("Ask anything — recipes are detected and generated automatically ✨")

with st.sidebar:
    st.header("Settings")
    model_choice = st.radio(
        "Choose a Chat Model",
        ["Google GenAI (Gemini)", "HuggingFace Hub"]
    )

@st.cache_resource
def load_model(choice):
    if choice == "Google GenAI (Gemini)":
        return ChatGoogleGenerativeAI(model="gemini-2.5-flash")

    else:
        llm = HuggingFaceEndpoint(
            repo_id="openai/gpt-oss-safeguard-20b",
            task="text-generation",
            max_new_tokens=2048
        )
        return ChatHuggingFace(llm=llm)

model = load_model(model_choice)

input_text = st.text_area(
    "Enter your prompt",
    placeholder="e.g. How do I make paneer butter masala?",
    height=120
)

generate_btn = st.button("🍳 Generate")

InputParser = PydanticOutputParser(pydantic_object=InputCheck)
RecipeParser = PydanticOutputParser(pydantic_object=Recipe)

prompt1 = PromptTemplate(
    template=(
        "Does the following input relate to a recipe?\n"
        "{input}\n\n{format_instruction}"
    ),
    input_variables=["input"],
    partial_variables={
        "format_instruction": InputParser.get_format_instructions()
    }
)

prompt2 = PromptTemplate(
    template=(
        "Provide a detailed recipe based on the following input.\n\n"
        "Include:\n"
        "- Recipe Name\n"
        "- Ingredients\n"
        "- Steps\n"
        "- Cooking Time\n"
        "- Difficulty Level\n"
        "- Nutrition Facts\n\n"
        "{input}\n\n{format_instruction}"
    ),
    input_variables=["input"],
    partial_variables={
        "format_instruction": RecipeParser.get_format_instructions()
    }
)

if generate_btn and input_text.strip():

    with st.spinner("Analyzing input..."):
        chain1 = prompt1 | model | InputParser
        result = chain1.invoke({"input": input_text})

    if result.input_check == "yes":

        with st.spinner("Generating recipe..."):
            chain2 = prompt2 | model | RecipeParser
            recipe = chain2.invoke({"input": input_text})

        st.success("Recipe Generated!")

        st.subheader(recipe.Recipe_Name)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Cooking Time**")
            st.write(recipe.Cooking_Time)

        with col2:
            st.markdown("**Difficulty**")
            st.write(recipe.Difficulty_Level)

        st.markdown("---")

        st.markdown("### Ingredients")
        st.write(recipe.Ingredients)

        st.markdown("### Steps")
        st.write(recipe.Steps)

        st.markdown("### Nutrition Facts")
        st.write(recipe.Nutrition_Facts)

        with st.expander("View Raw JSON"):
            st.json(recipe.model_dump())

    else:
        st.warning("This input does not seem related to a recipe.")

elif generate_btn:
    st.warning("Please enter some text first.")
