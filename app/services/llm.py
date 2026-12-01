from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from app.core.config import settings
from app.schemas.schemas import ParsedResume
from dotenv import load_dotenv
load_dotenv()


llm = ChatGoogleGenerativeAI(model=settings.LLM_MODEL)
resume_parser = llm.with_structured_output(ParsedResume)

BASE_DIR = Path(__file__).resolve().parent.parent.parent
parsing_prompt_path = BASE_DIR / "templates" / "prompts" / "resume_parsing_prompt.txt"

resume_parsing_prompt = ChatPromptTemplate.from_messages([
    ("system", parsing_prompt_path.read_text(encoding="utf-8")),
    ("human", "Parse the following resume:\n\n{resume_text}")
])

resume_parsing_chain = resume_parsing_prompt | resume_parser

async def parse_resume_service(resume_text: str) -> ParsedResume:
    result = await resume_parsing_chain.ainvoke({"resume_text" : resume_text})
    return result