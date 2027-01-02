from anthropic import Anthropic
from dotenv import load_dotenv


INPUT_PRICE = 0.10 / 1_000_000
OUTPUT_PRICE = 0.50 / 1_000_000
SYSTEM = "Tu ne parles que de jeux vidéo. Refuse les autres sujets. Deux phrases maximum." 


def get_cost(response) -> float:
    """Returns the cost of one call in dollars."""
    usage = response.usage
    return usage.input_tokens * INPUT_PRICE + usage.output_tokens * OUTPUT_PRICE


def ask(client, messages):
    """Take a list of messages, and return the response."""
    return client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=300,
        thinking={"type": "disabled"},
        system=SYSTEM,
        messages=messages,
    )


def get_text(response) -> str:
    """Extract the text from a response."""
    return "".join(block.text for block in response.content if block.type == "text")


def main() -> None:
    load_dotenv()
    client = Anthropic()
    messages = []
    cost = 0
    while True:
        prompt = input("Toi : ")
        if prompt == "stop":
            break
        if not prompt:
            continue
        messages.append({"role": "user", "content": prompt})
        response = ask(client, messages)
        text = get_text(response)
        print(f"Assistant : {text}")
        cost += get_cost(response)
        messages.append({"role": "assistant", "content": text})
    print(f"Coût : {cost} $")

