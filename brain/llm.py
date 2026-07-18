from ollama import chat 


class LLMClient:
    def __init__(self,model:str):
        self.model = model
        self.messages = []

    def ask(self,message:str):
        # add the users message yo the conversation 
        self.messages.append({"role":"user","content": message})


        # send the entire conversation to ollama
        response = chat(model=self.model,messages=self.messages)
        
        #extract the AI's reply
        ai_message = response["message"]["content"]

        # save thr AI's reply so it remembers it
        self.messages.append({"role":"assistant","content": ai_message})

        return ai_message

        