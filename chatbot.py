from google import genai
from google.genai import types
import os
from dotenv import load_dotenv
from config import APP_NAME, VERSION, MODEL, MAX_HISTORY, PERSONALITIES



load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


conversation_history=[]


def ask_ai(question, personality):
    conversation_history.append(
        types.Content(role="user", parts=[types.Part(text=question)])
    )

    # only send last max_history messaages

    recent_history= conversation_history[-MAX_HISTORY:]


    response = client.models.generate_content(
        model= MODEL,
        contents=recent_history,
        config=types.GenerateContentConfig(
            system_instruction=personality
        )
    )


    ai_reply = response.text
    conversation_history.append(
        types.Content(role="model", parts=[types.Part(text=ai_reply)])
    )

    return ai_reply




def show_menu():
    print("\nChoose a Personality:")

    for key, value in PERSONALITIES.items():
        print(f"{key}. {value['name']}")



def get_personality():
    show_menu()
    choice = input('\nEnter Number (1-4): ').strip()

    if choice not in PERSONALITIES:
        print("Invalid Choice. Using Assistant.")
        choice = "1"

    name = PERSONALITIES[choice]["name"]
    instruction = PERSONALITIES[choice]["prompt"]

    if choice == "4":
        instruction = input("Describe the Personality: ")
        name = "Custom"

    return name, instruction


def show_summary():
    total = len(conversation_history) // 2

    print("\n---- Conversation Summary -----")
    print(f"Total Exchanges: {total}")

    if total > 0:
        user_messages = [
            msg.parts[0].text
            for msg in conversation_history
            if msg.role == "user"
        ]

        print("Recent Topics:")

        for msg in user_messages[-3:]:
            print(f"  - {msg[:60]}")




def main():
    print("=" * 50)
    print(f"  {APP_NAME} v{VERSION}")
    print("=" * 50)
    print("Commands: quit | history | reset | menu")

    personality_name, personality_instruction = get_personality()
    print(f"\nStarting as: {personality_name}")
    print("-" * 50)

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            elif user_input.lower() == "quit":
                show_summary()
                print("\nGoodbye!")
                break

            elif user_input.lower() == "history":
                show_summary()

            elif user_input.lower() == "reset":
                conversation_history.clear()
                print("Conversation reset.")

            elif user_input.lower() == "menu":
                personality_name, personality_instruction = get_personality()
                print(f"Switched to: {personality_name}")

            else:
                response = ask_ai(user_input, personality_instruction)
                print(f"\n{personality_name}: {response}")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break

        except Exception as e:
            print(f"Error: {e}")
            print("Please try again.")

if __name__== "__main__":
    main()