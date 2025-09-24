from google import generativeai as genai
import config

genai.configure(api_key=config.GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")

def generate_response(prompt):
    response = model.generate_content(prompt)
    return response.text

def silly_prompt():
    print("Welcome to the AI Prompt Tutorial!")
    print("In this tutorial, we will explore how to create effective prompts for AI models.")
    print("Let's start with a simple example, make it more complex and add context to it.")
    
    vague_prompt = input("Enter a vague prompt (Ex: 'Talk about technology'): ")
    print(f"Your vague prompt is: {vague_prompt}")
    vague_response = generate_response(vague_prompt)
    print(f"AI's response to the vague prompt:\n{vague_response}\n")
    
    specific_prompt = input("Enter a specific prompt (Ex: 'Discuss the impact of AI on healthcare'): ")
    print(f"Your specific prompt is: {specific_prompt}")
    specific_response = generate_response(specific_prompt)
    print(f"AI's response to the specific prompt:\n{specific_response}\n")

    contextual_prompt = input("Enter a contextual prompt (Ex: 'Given the advancements in healthcare, discuss AI's impact on the healthcare industry'): ")
    print(f"Your contextual prompt is: {contextual_prompt}")
    contextual_response = generate_response(contextual_prompt)
    print(f"AI's response to the contextual prompt:\n{contextual_response}\n")

    # Reflection Questions
    print("Reflection Questions:")
    print("1. How did the response change with the specificity of the prompt?")
    print("2. How did AI's response improve with added context?")
    print("3. Which prompt produced the most relevant and detailed response?")

silly_prompt()