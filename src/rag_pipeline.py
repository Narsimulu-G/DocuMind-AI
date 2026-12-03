
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()


def answer_question(vector_db, question):

    # Step 1: Retrieve relevant documents

    docs = vector_db.similarity_search(
        question,
        k=4
    )

    if not docs:
        return "No relevant information found in the uploaded documents.", []

    # Step 2: Prepare context

    context = "\n\n".join(
        f"Source: {doc.metadata.get('source')}, "
        f"Page: {doc.metadata.get('page', 0) + 1}\n"
        f"{doc.page_content}"
        for doc in docs
    )

    # Step 3: Check API key

    import streamlit as st

    google_api_key = (
        
        os.getenv("GOOGLE_API_KEY")
        or st.secrets.get("GOOGLE_API_KEY")
)

    if not google_api_key:
        raise ValueError("GOOGLE_API_KEY is missing.")

    # Step 4: Initialize Gemini

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=google_api_key
    )

    # Step 5: Create structured prompt

    prompt = f"""
    You are DocuMind, an intelligent AI document assistant.

    Answer the user's question using ONLY the supplied context.

    Do not use outside knowledge.

    If the answer is unavailable, clearly state:
    "This information is not available in the uploaded documents."

    IMPORTANT FORMATTING INSTRUCTIONS:

    1. Use proper Markdown formatting.
    2. Start with a heading called "Summary".
    3. Write the main answer below the Summary heading.
    4. Use meaningful headings for additional sections.
    5. Use bullet points wherever appropriate.
    6. Use numbered lists for step-by-step information.
    7. Highlight important terms using bold formatting.
    8. Keep paragraphs readable and concise.
    9. Do not return JSON.
    10. Do not return Python lists or dictionaries.
    11. Do not include technical metadata or signatures.
    12. Do not invent facts that are absent from context.

    Mention relevant document page numbers in your answer.

    CONTEXT:

    {context}

    USER QUESTION:

    {question}

    FORMAT YOUR ANSWER USING MARKDOWN:

    ## Summary

    Write the answer here.

    ## Key Points

    - Point 1
    - Point 2

    ## Conclusion

    Write a short conclusion when appropriate.
    """

    # Step 6: Generate answer

    response = llm.invoke(prompt)

    # Step 7: Extract clean text from Gemini response

    content = response.content

    if isinstance(content, str):

        answer = content

    elif isinstance(content, list):

        text_parts = []

        for item in content:

            if isinstance(item, dict):

                if item.get("type") == "text":

                    text_parts.append(item.get("text", ""))

            elif isinstance(item, str):

                text_parts.append(item)

        answer = "\n".join(text_parts)

    else:

        answer = str(content)

    return answer, docs
