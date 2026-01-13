# GET vs POST & Vhost

A tiny Flask app that behaves differently based on HTTP method and Hostname. 

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then visit `http://localhost:8000/`.

## Try it with curl

```bash
curl http://localhost:8000/

curl -X POST http://localhost:8000/ \
  -H 'Content-Type: application/json' \
  -d '{"dance":"tango"}'

curl -X DELETE http://localhost:8000/

curl http://localhost:8000/mood
curl -X POST http://localhost:8000/mood -H 'Content-Type: application/json' -d '{"mood":"feral"}'
```

## Docker

```bash
docker build -t webworkshop1 .
docker run --rm -p 8000:8000 webworkshop1
```

Visit `http://localhost:8000/`.

License: Freeware. (idk, this is the license which the fontfile had lol.)
