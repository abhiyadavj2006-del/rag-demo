"""Tiny RAG sketch: chunk notes, embed with Chroma, answer with LangChain.
Demo mode prints chunks when no API key is set."""
import os
NOTES=["HackIndia skill checks: 10 questions, 7 to pass.","Free accounts get 3 skill checks per day."]
def retrieve(query):
    return [n for n in NOTES if any(w.lower() in n.lower() for w in query.split())] or NOTES
def answer(query):
    context='\n'.join(retrieve(query))
    if not os.getenv('OPENAI_API_KEY'):
        return f'[demo] Context:\n{context}'
    from langchain_openai import ChatOpenAI
    return ChatOpenAI(model='gpt-4o-mini').invoke(f'Answer from context:\n{context}\nQ: {query}').content
if __name__=='__main__':
    print(answer('How many skill checks per day?'))
