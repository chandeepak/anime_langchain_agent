import os
from dotenv import load_dotenv
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("KEY")
if not api_key:
    raise ValueError("api key not in .env")

anime_list={
    "naruto": {
        "genre":"shounen",
        "power":"chakra"
    },
    "bleach": {
        "genre":"shounen",
        "power":"hollow"
    },
    "one_piece": {
        "genre":"shounen",
        "power":"devil_fruit"
    },
    "fairy_tail": {
        "genre":"seinen",
        "power":"will"
    }
    }

@tool
def get_anime_info(anime)->str:
    """Return complete info"""
    anime=anime.lower().strip()
    if anime in anime_list:
        return anime_list[anime]["genre"],anime_list[anime]["power"]
    
@tool
def get_anime_genre(anime)->str:
    """return onky genre of anime"""
    anime=anime.lower().strip()
    if anime in anime_list:
        return anime_list[anime]["genre"]
    else:
        return(f"anime not in list")
    
    
model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite",temperature=0,api_key=api_key)
tools = [get_anime_info,get_anime_genre]
agent = create_agent(model = model, tools=tools,system_prompt="""you are a huge anime nerd and know a lot regarding anime, but for now when a question is asked you will only respond with the given anime_list dictionary, using only the given tools""")

def main():
    question=input("Enter your query: ")
    response = agent.invoke({
        "messages":[
            {
                "role":"user",
                "content":question
            }
        ]
            
    },config={"recursive_limit":10}
    )
    print(response["messages"][-1].content)
        
if __name__ =="__main__":
    main()

