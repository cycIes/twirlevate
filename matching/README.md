# Partner matching

This project is for experimenting with matching collegiate ballroom dancers under the YCN point system. Valid dancer pairings are scored by comparing attributes and pairing scores are maximized to return a final matching.

This project has three main components. Two are python files that can be executed, made for testing and proof of concept purposes. The last is a mini service that receives JSON POST requests.

## Matching rules

Final matchings are made such that:
1. Matchings are between one leader and one follower (switches can be either role)
2. Matchings are created for each style (i.e. dancer 1 and 5 could be matched for Standard and dancer 1 and 4 could be matched for Smooth)
3. In the final matching, a dancer is matched with at most one dancer per style
4. Partners can vary across styles but consistent partnerships are preferred
5. The final matching maximizes the number of dancers who receive at least one partner
6. The final matching returns the most compatible overall set of matchings

## Scoring

## Component overviews

### Many-to-many matching simulator
The simulator generates a pool of dancers with randomized attributes and returns a set of internal matchings.

### One-to-many matching simulator
The simulator generates a target (user) dancer and a pool of dancers with randomized attributes, then returns the dancers ranked by compatibility.

### One-to-many service
The service receives a json of a target dancer and a list of dancers (see `example_request.json` for examples of the format) and outputs a ranked list of dancers by compatibility.

## Usage guide
### Dependencies

Activate a virtual venv (`.\.venv\Scripts\Activate.ps1` on Windows) and install dependencies.

FastAPI with Pydantic
- Only for running the app, which matches
- To set up, personally my steps were:
    1.  [Install](https://docs.astral.sh/uv/getting-started/installation/) uv
    2. `uv init --app` to generate `pyproject.toml` and `uv.lock`
    3. `uv add "fastapi[standard]" pydantic ortools`

Google OR-tools
- For the many-to-many case only; used to enforce rules on and solve for the final matching
- See [docs](https://developers.google.com/optimization)

### Running

The only files that should be run are `many_to_many_matching.py` and `one_to_many_matching.py`. The files can be run with a Python interpreter or run with `uv run file.py`. These files will print the results to the terminal. The list randomly generated dancers can be viewed in the records folder.

To test the service, start FastAPI with `uv run fastapi dev src/main.py` and navigate to http://127.0.0.1:8000/docs in your browser. You can test the POST request with "try it yourself".
