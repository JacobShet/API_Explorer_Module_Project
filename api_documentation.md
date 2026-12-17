# API Documentation

## 1. JSONPlaceholder

### Base URL
https://jsonplaceholder.typicode.com

### Authentication
None - JSONPlaceholder is a public practice api

### Tested Endpoints
METHOD      PATH                        Description

GET         /users                      Retrieve a collection of all users.
GET         /posts?userId=5             Retrieve all posts belonging to user 5 using a query. parameter.
GET         /users/3/posts              Retrieve posts belonging to user 3 through a nested resource endpoint.
POST        /posts                      Create and send a new post to the API.

Example Response Shape:
- GET /users - returns a list of user objects containing fields such as id, name, username, and email.
- GET /posts?userId=5 - returns a list of post objects containing fields such as userId, id, title, and body.
- GET /users/3/posts - returns a list of post objects associated with user 3.
- POST /posts - returns a single post object containing fields such as id, title, body, and userId.

### Rate Limits
During testing JSONPlaceholder returned the following rate-limit headers:

- X-RateLimit-Limit: 3600000
- X-RateLimit-Remaining: 3599950
- X-RateLimit-Reset: 1794776420

Because JSONPlaceHolder is a testing API these are simulated values and no actual rate-limit enforcement was tested.

### Unexpected Behavior
JSONPlaceholder returned rate-limit headers with each response, but their values remained consistent across repeated program executions. Since JSONPlaceholder is a simulated API, these headers do not appear to reflect live request activity or dynamically updated rate limits.

## 2. Pokeapi

### Base URL
https://pokeapi.co/api/v2

### Authentication
None - PokeAPI is a public API

### Tested Endpoints
METHOD              PATH                            DESCRIPTION        
GET                 /pokemon/249                    Retrieve information about a specified pokemon.
GET                 /type/14                        Retrieve information about pokemon type and the specified pokemon.
GET                 /pokemon-species/{pokemon_id}   Retrieve information about pokemon species for the specified pokemon.

Example Response Shape:
- GET /pokemon/249 - Returns a pokemon object containing fields such as name, height, weight, abilities, and types.
- GET /type/14 - Returns a type object containing fields such as name, damage_relations, and pokemon.
- GET /pokemon-species/{pokemon_id} - Returns a species object containing fields such as name, is_legendary, and capture_rate.

### Rate Limits
PokeAPI doesn't return rate-limit headers in my observed response testing. It's published policy asks users to follow fair-use guidelines.

### Unexpected Behavior
The amount of nested data returned by the API and the additional code required to access specific values was surprising. I had to navigate nested dictionaries instead of accessing values directly, such as using pokemon['name'] to retrieve a pokemon's name. This made working with the API more complex then anything encountered before. 

## 3. REST Countries

### Base URL
https://api.restcountries.com/countries/v5

### Authentication
Api key

### Tested Endpoints
METHOD              PATH                        DESCRIPTION
GET                 /names.common/Japan         Retrieve country information for Japan using its common name.
GET                 /region/Asia                Retrieve countries belonging to the Asian region.
GET                 /names.common/Japasia       Test a country lookup using a made up, nonexistent country name to observe how the API handles an unsuccessful search.

Example Response Shapes:
- GET /names.common/Japan - Returns a country object containing nested fields such as names, capital, population, and region.
- GET /region/Asia - Returns a collection of country objects containing country information including names, capitals, and population data.
- GET /names.common/Japasia returns a response with an empy data.objects collection because no matching country was found.
### Rate Limits
REST Countries did not expose any rate-limit headers in my testing. According to the documentation, the free plan allows a limit of 1000 requests per month with a throughput limit of 20 requests every 10 seconds.
### Unexpected Behavior
After building the code to explore the API it came to my attention that all previous versions before v5 had been depreciated. This meant a few things, for starters, to test the data properly instead of useing their demo country of Canada, I had to create a free api key. This change in version also meant that I had to refactor my code to the new naming conventions. This was also the most difficult api to navigate due to the amount of nested dictionaries. 