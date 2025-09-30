import streamlit as st

class AssistantGUI:
    def __init__(self, assistant):
        self.assistant = assistant
        self.messages = assistant.messages
        self.employee_information = assistant.employee_information

    def get_response(self, user_input):
        return self.assistant.get_response(user_input)

    def render_messages(self):
        messages = self.messages

        for message in messages:
            if message["role"] == "user":
                st.chat_message("human").markdown(message["content"])
            if message["role"] == "ai":
                st.chat_message("ai").markdown(message["content"])

    def set_state(self, key, value):
        st.session_state[key] = value

    def render_user_input(self):
        user_input = st.chat_input("Type your query here...", key="input")
        if user_input and user_input.strip() != "":
            # Display user message
            st.chat_message("human").markdown(user_input)

            # Generate assistant response
            response_generator = self.get_response(user_input)
            with st.chat_message("ai"):
                response = st.write_stream(response_generator)

            # Update conversation history
            self.messages.append({"role": "user", "content": user_input})
            self.messages.append({"role": "ai", "content": response})

            self.set_state("messages", self.messages)

    def render(self):
        # Sidebar (branding + CA information)
        with st.sidebar:
            st.image(
                "https://venturebuddy.com/assets/logo.png",  # <-- Replace with actual VentureBuddy logo if available
                caption="VentureBuddy",
                use_container_width=True
            )
            st.title("Chartered Accountant Assistant")

            st.subheader("CA Information")
            st.write(self.employee_information)

            st.markdown("---")
            st.caption("⚖️ Powered by VentureBuddy RAG Assistant")

        # Render chat history
        self.render_messages()

        # Render input field
        self.render_user_input()
