from pathlib import Path
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from app.core.config import settings
from app.schemas.schemas import ParsedResume, ReviewResult
from dotenv import load_dotenv
load_dotenv()


llm = ChatGoogleGenerativeAI(model=settings.LLM_MODEL)
resume_parser_model = llm.with_structured_output(ParsedResume)

BASE_DIR = Path(__file__).resolve().parent.parent.parent
parsing_prompt_path = BASE_DIR / "app" / "templates" / "prompts" / "resume_parsing_prompt.txt"

resume_parsing_prompt = ChatPromptTemplate.from_messages([
    ("system", parsing_prompt_path.read_text(encoding="utf-8")),
    ("human", "Parse the following resume:\n\n{resume_text}")
])

resume_parsing_chain = resume_parsing_prompt | resume_parser_model

async def resume_parse_service(resume_text: str) -> ParsedResume:
    result = await resume_parsing_chain.ainvoke({"resume_text" : resume_text})
    return result


resume_review_model = llm.with_structured_output(ReviewResult)
review_prompt_path = BASE_DIR / "app" / "templates" / "prompts" / "resume_review_prompt.txt"

resume_review_prompt = ChatPromptTemplate.from_messages([
    ("system", review_prompt_path.read_text(encoding="utf-8")),
    ("human", "Here is the Parsed Resume:\n{parsed_resume}\nTarget Job Title:\n{target_job}\nJob Description:\n{job_description}")
])

resume_review_chain = resume_review_prompt | resume_review_model

async def resume_review_service(parsed_resume: ParsedResume, target_job: str, job_description: str):
    result = await resume_review_chain.ainvoke({"parsed_resume": parsed_resume.model_dump_json(indent=2), "target_job": target_job, "job_description": job_description})
    return result