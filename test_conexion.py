from langchain_aws import ChatBedrock
from dotenv import load_dotenv

load_dotenv()

llm = ChatBedrock(
    model_id="us.anthropic.claude-3-5-haiku-20241022-v1:0",
    region_name="us-east-1",
    credentials_profile_name="PS-PowerUserAccess-891377180652",  # ← agregar esto
    model_kwargs={"temperature": 0},
)
print(llm.invoke("Responde solo: Bedrock funcionando ").content)