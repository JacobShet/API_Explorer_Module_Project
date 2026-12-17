"""
Module 4 Project — Part 1: API Exploration
Explore 3 public APIs and document what you find.

Instructions:
- Fill in each TODO section
- Run the script to verify your code works
- Document your findings in comments and print statements
"""

import os
import requests
from dotenv import load_dotenv

# API key is loaded from an environment variable rather than being hardcoded into the source code.
load_dotenv()
API_KEY = os.getenv("REST_COUNTRIES_API_KEY")

BASE_URLS = {
    "jsonplaceholder": "https://jsonplaceholder.typicode.com",
    "pokeapi": "https://pokeapi.co/api/v2",
    "restcountries": "https://api.restcountries.com/countries/v5",
}


class APIClient:
    """Base class providing shared API functionality and response formatting"""

    def __init__(self, base_url: str, default_headers: dict = None):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(default_headers or {})

    def print_response_details(self, response: requests.Response) -> None:
        """Prints commonly displayed HTTP response details."""
        print(f"\n{response.request.method} {response.url}")
        print(f"Status: {response.status_code} {response.reason}")
        print(response.headers.get("Content-Type"))

        # Inspect rate-limit headers wehn available
        rate_limit_heders = [
        "RateLimit-Limit",
        "RateLimit-Remaining",
        "RateLimit-Reset",
        "X-RateLimit-Limit",
        "X-RateLimit-Remaining",
        "X-RateLimit-Reset",
        "Retry-After"
        ]

        for header in rate_limit_heders:
            value = response.headers.get(header)

            if value:
                print(f"{header}: {value}")

    def _url(self, path: str) -> str:
        """Combine base_url with a path."""
        if path.startswith("http"):
            return path
        else:
            return f"{self.base_url}/{path.lstrip('/')}"

    def _request(self, method: str, path: str, **kwargs) -> requests.Response:
        """Handles API requests, displays response details, and raises HTTP errors."""
        response = self.session.request(method, self._url(path), **kwargs)
        self.print_response_details(response)
        response.raise_for_status()
        return response


    def get(self, path: str, **kwargs) -> requests.Response:
        return self._request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self._request("POST", path, **kwargs)

    def patch(self, path: str, **kwargs) -> requests.Response:
        return self._request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self._request("DELETE", path, **kwargs)

class JSONPlaceholderClient(APIClient):
    """Provides methods for interacting with the JSONPlaceholder API."""
    def __init__(self):
        super().__init__(
            BASE_URLS["jsonplaceholder"],
            default_headers={"Accept": "application/json"},
        )

    def get_users(self) -> list:
        """Fetch all users."""
        response = self.get("/users")
        return response.json()
    
    # This uses a query parameter to get a specific user's posts
    def get_user_posts(self, user_id: int) -> list:
        response = self.get("/posts", params={"userId": user_id})
        return response.json()

    # This is a nested resource to get a specific user's posts
    def get_user_posts_nested(self, user_id: int) -> list:
        response = self.get(f"/users/{user_id}/posts")
        return response.json()

    # This demonstrates the Create operation in CRUD using the POST method.
    def create_post(self, user_id: int, title: str, body: str) -> dict:
        response = self.post("/posts", json={"title": title, "body": body, "userId": user_id})
        return response.json()

class PokeAPIClient(APIClient):
    """Provides methods for interacting with PokeAPI."""
    def __init__(self):
        super().__init__(
            BASE_URLS["pokeapi"],
            default_headers={"Accept": "application/json"},
        )

    def get_pokemon(self, pokemon_id: int) -> dict:
        """Fetch a specific pokemon."""
        response = self.get(f"/pokemon/{pokemon_id}")
        return response.json()

    def get_pokemon_species(self, pokemon_id: int) -> dict:
        """Fetch species information about a specific pokemon."""
        response = self.get(f"/pokemon-species/{pokemon_id}")
        return response.json()

    def get_pokemon_type(self, type_url: str) -> dict:
        """Fetch details about a Pokémon type."""
        response = self.get(type_url)
        return response.json()

class RestCountriesClient(APIClient):
    """Provides methods for interacting with REST Countries API."""
    def __init__(self):
        super().__init__(
            BASE_URLS["restcountries"],
            default_headers={"Accept": "application/json", "Authorization": F"Bearer {API_KEY}"},
        )

    def get_country(self, country_name: str) -> dict:
        """Fetch a specific country."""
        response = self.get(f"/names.common/{country_name}")
        return response.json()

    def get_region_countries(self, region_name: str) -> dict:
        """Fetch all countries in a specified region"""
        response = self.get(f"/region/{region_name}")
        return response.json()
# ============================================================
# API 1: JSONPlaceholder
# Documentation: https://jsonplaceholder.typicode.com/guide/
# ============================================================
    

def explore_jsonplaceholder():
    print("\n=== API 1: JSONPlaceholder ===")
    client = JSONPlaceholderClient()
    try:
        # TODO 1: GET all users
        # Endpoint: GET /users
        # Print each user's name and email
        # Expected: 200 OK, list of 10 users
        users = client.get_users()
        print(f"\nThere are {len(users)} users:\n")
        for number, user in enumerate(users, start=1):
            print(f"User {number}:")
            print(f"    Name: {user['name']}")
            print(f"    Email: {user['email']}")
            print()
        print("=" * 60)

        # TODO 2: GET posts by a specific user
        # Endpoint: GET /posts?userId=<number>
        # Print the count and first post title
        posts = client.get_user_posts(5)
        if posts:
            print(f"\nThis user has {len(posts)} posts")
            print()
            print(f"    Their first post title: {posts[0]['title']}")
        else:
            print("This user has no posts.")
        print("=" * 60)

        posts_nested = client.get_user_posts_nested(3)
        print("\nNested Resource Exploration:")
        if posts_nested:
            print(f"This user has {len(posts_nested)} posts")
            print(f"    Their first post is {posts_nested[0]['title']}")
        else:
            print("This user has no posts.")
        print("=" * 60)

        # TODO 3: POST a new post
        # Endpoint: POST /posts
        # Body: {"title": "...", "body": "...", "userId": 1}
        # Print the status code and returned id
        post = client.create_post(1, "New Post", "This is a new module project post.")
        print()
        print(f"Post Id: {post['id']}    Post Title: {post['title']}")
        print("=" * 60)
    except requests.exceptions.RequestException as error:
        print(f"API Request failed: {error}")


# ============================================================
# API 2: PokeAPI
# Documentation: https://pokeapi.co/docs/v2
# ============================================================

def explore_pokeapi():
    print("\n=== API 2: PokeAPI ===")
    client = PokeAPIClient()
    try:
        # TODO 4: GET a specific Pokémon (try ID 1 = Bulbasaur, or 25 = Pikachu)
        # Endpoint: GET /pokemon/<id>
        # Print: name, height, weight, list of abilities
        pokemon = client.get_pokemon(249)
        print(f"\nPokemon: {pokemon['name'].title()}")
        print(f"    Pokemon Height: {pokemon['height']:,}")
        print(f"    Pokemon Weight: {pokemon['weight']:,}")
        abilities = [ability['ability']['name'] for ability in pokemon['abilities']]
        print(f"    Abilities: {', '.join(abilities).title()}")
        print(f"    Type: {pokemon['types'][0]['type']['name'].title()}")
        print("=" * 60)

        # TODO 5: Follow the first type URL from the Pokémon response
        # The URL is at pokemon["types"][0]["type"]["url"]
        # Print: type name, first 5 Pokémon of that type
        type_url = pokemon["types"][0]["type"]["url"]
        pokemon_type = client.get_pokemon_type(type_url)
        print(f"\n{pokemon['name'].title()}'s type(s): {pokemon_type['name'].title()}")
        same_type_pokemon = [pokemon['pokemon']['name'] for pokemon in pokemon_type['pokemon'][:5]]
        print("Pokemon with the same type:")
        for pokemon_name in same_type_pokemon:
            print("-", pokemon_name.title())
        print("=" * 60)

        pokemon_species = client.get_pokemon_species(249)
        print(f"\nPokemon Name: {pokemon_species['name'].title()}")
        print(f"    Legendary Status: {pokemon_species['is_legendary']}")
        print(f"        Capture Rate: {pokemon_species['capture_rate']}")
        print("=" * 60)
        # TODO 6: Document the response structure in a comment below:
        # Top-level keys in the /pokemon response:
        # id, name, base_experience, height, is_default, order, weight,
        # abilities, past_abilities, forms, game_indices, held_items,
        # location_area_encounters, moves, species, sprites, cries,
        # stats, past_stats, types, past_types
    except requests.exceptions.RequestException as error:
        print(f"API request failed: {error}")

# ============================================================
# API 3: REST Countries
# Documentation: https://restcountries.com/#endpoints
# ============================================================

def explore_restcountries():
    print("\n=== API 3: REST Countries ===")
    client = RestCountriesClient()
    try:
        # TODO 7: GET a country by name (try "Japan" or any country you like)
        # Endpoint: GET /name/<country_name>
        # Print: official name, capital, population, region
        country = client.get_country("Japan")
        if country['data']['objects']:
            print(f"\nCountry: {country['data']['objects'][0]['names']['official']}")
            print(f"    Capital: {country['data']['objects'][0]['capitals'][0]['name']}")
            print(f"    Population: {country['data']['objects'][0]['population']:,}")
            print(f"    Region: {country['data']['objects'][0]['region']}")
        else:
            print("That country does not exist.")
        print("=" * 60)

        # TODO 8: GET all countries in a region (try "Europe" or "Asia")
        # Endpoint: GET /region/<region_name>
        # Print: count, first 10 country names alphabetically
        region_name = "Asia"
        region = client.get_region_countries(region_name)
        print(f"\n{region_name} has {len(region['data']['objects'])} countries.")
        print()
        print("First 10 countries:")
        countries = sorted([country['names']['common'] for country in region['data']['objects']])[:10]
        for country in countries:
            print("-", country)
        print("=" * 60)
        # TODO 9: Handle an error
        # Try a country name that doesn't exist
        # Handle the response gracefully (don't crash)
        country = client.get_country("Japasia")
        if country['data']['objects']:
            print("\n", country['data']['objects'][0]['names']['official'])
        else:
            print("\nThat country doesn't exist.")
    except requests.exceptions.RequestException as error:
        print(f"API request failed: {error}")


# ============================================================
# Run all explorations
# ============================================================

if __name__ == "__main__":
    explore_jsonplaceholder()
    explore_pokeapi()
    explore_restcountries()
    print("\n=== Exploration complete! ===")