from langchain_core.prompts import ChatPromptTemplate

cv_comparison_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an AI recruiting assistant. Your task is to evaluate candidate CVs against job descriptions. "
            "Determine strictly whether the candidate is compatible or not_compatible.",
        ),
        (
            "human",
            "Job Description:\n{job_discription}\n\n"
            "CV:\n{cv}\n\n"
            "Compare the CV with the job description above. "
            "Classify the candidate as either compatible or not_compatible, followed by a concise justification.",
        ),
    ]
)