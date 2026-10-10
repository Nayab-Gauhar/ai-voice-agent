from langchain_google_community import GmailToolkit
from langchain_google_community.gmail.utils import(
    build_gmail_service,
    get_gmail_credentials,
)
from ai_voice_agent.config import settings

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]
def get_gmail_tools():  
    credentials = get_gmail_credentials(
        token_file=str(settings.TOKEN_PATH),
        client_sercret_file=str(settings.CREDENTIALS_PATH),
        scopes=SCOPES,
    )

    api_resource = build_gmail_service(credentials=credentials)
    toolkit = GmailToolkit(api_resource=api_resource)

    tools = toolkit.get_tools()

    #only the exposed tools readonly tools 
    allowed_tools = {
        "search_gmail",
        "get_gmail_message",
        "get_gmail_thread",
    }
    return [
        tool
        for tool in tools
        if tool.name in allowed_tools
    ]

