
from langchain_openai import ChatOpenAI

def main():
    # use ChatOpenAI class to initialize llm
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        api_key=""
    )
    
    llm.invoke ("What's AI ")
    print("hello")

if __name__ == "__main__":
    main()