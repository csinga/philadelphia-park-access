# Which blocks are a short walk from a park?

A fence or railroad crossing can put a nearby park out of walking range. This Philadelphia-inspired exercise routes residents to entrances and tests an additional pedestrian link.

The sample crossing raises walking access from 46.7% to 86.7%. Block D remains disconnected.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python parks.py
python parks.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](parks.py) · [Tests](test_parks.py)

## How it works

Start a multi-source shortest-path search at all entrances. Walk links are bidirectional with positive lengths in meters. A block is served when its shortest available walk is at most the stated limit. Unreachable blocks stay in the population denominator. Add the proposed link and repeat.

## Interpretation and limits

The block populations, park names and network are invented. The model assumes one access point per block. Verify entrances, opening times, pedestrian infrastructure and grade before applying this to an actual neighborhood.

Author · Cedric Singa
