from pydantic import BaseModel, Field, ValidationError
from anthropic import Anthropic
from dotenv import load_dotenv


SYSTEM = """Remplis la fiche de profil du joueur de jeux vidéo à partir de la requête.
N'utilise que ce qui est écrit, jamais tes connaissances.
Si une information manque, réponds null, ou une liste vide."""

class PlayerProfile(BaseModel):
    liked_games: list[str] = Field(description="Titres des jeux aimés")
    disliked_games: list[str] = Field(description="Titres des jeux non appréciés")
    min_release_year: int | None = Field(ge=1950, description="Année de sortie la plus ancienne admise (incluse)")
    max_release_year: int | None = Field(ge=1950, description="Dernière année de sortie admise (incluse)")
    genres: list[str] = Field(description="Genres demandés par le joueur")

def extract_profile(client, request):
    response = client.messages.parse(
        model="claude-haiku-5-5",
        max_tokens=300,
        thinking={"type": "disabled"},
        system=SYSTEM,
        messages=[{"role": "user", "content": request}],
        output_format=PlayerProfile
    )
    profile = response.parsed_output
    return profile

if __name__ == "__main__":
    load_dotenv()
    client = Anthropic()
    request = input("Ta demande : ")
    try:
        profile = extract_profile(client, request)
    except ValidationError:
        print("Je n'ai pas compris ta demande.")
    else:
        if profile is None:
            print("Je n'ai pas compris ta demande.")
        else:
            print({k: v if v not in (None, []) else "Non précisé" for k, v in profile.model_dump().items()})

    



