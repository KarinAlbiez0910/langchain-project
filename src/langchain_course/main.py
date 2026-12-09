from dotenv import load_dotenv
import os

load_dotenv()

def main() -> None:
    print(os.environ.get("OPEN_API_KEY"))
    print("Hello from langchain-course!")

if __name__ == "__main__": 
    main()



