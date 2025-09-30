from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# Import system prompt & welcome message from your constants
from prompts import SYSTEM_PROMPT, WELCOME_MESSAGE


class Assistant:
    def __init__(
        self,
        llm,
        system_prompt=SYSTEM_PROMPT,
        message_history=None,
        vector_store=None,
        employee_information=None,
    ):
        """
        AI Assistant for VentureBuddy CA
        - llm: Language model (e.g., ChatGoogleGenerativeAI for Gemini)
        - system_prompt: Defines assistant personality and behavior
        - message_history: Stores ongoing conversation
        - vector_store: RAG-enabled retriever (Chroma/Supabase)
        - employee_information: Contextual info about the CA/user
        """

        self.system_prompt = system_prompt
        self.llm = llm
        self.messages = message_history if message_history else []
        self.vector_store = vector_store
        self.employee_information = employee_information

        self.chain = self._get_conversation_chain()

    def get_response(self, user_input: str):
        """
        Stream AI response for the given user input
        """
        return self.chain.stream(user_input)

    def _get_conversation_chain(self):
        """
        Define the conversation pipeline:
        - Inject system prompt
        - Maintain conversation history
        - Include employee info & retrieved docs
        - Pass to LLM and output parser
        """

        prompt = ChatPromptTemplate(
            [
                ("system", self.system_prompt),
                MessagesPlaceholder("conversation_history"),
                ("human", "{user_input}"),
            ]
        )

        output_parser = StrOutputParser()

        chain = (
            {
                "retrieved_policy_information": self.vector_store.as_retriever()
                if self.vector_store
                else lambda x: "No compliance documents found.",
                "employee_information": lambda x: self.employee_information,
                "user_input": RunnablePassthrough(),
                "conversation_history": lambda x: self.messages,
            }
            | prompt
            | self.llm
            | output_parser
        )
        return chain
