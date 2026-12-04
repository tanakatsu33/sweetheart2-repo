import json
import re
from pathlib import Path


def words(s):
    return re.findall(r"[^\W_]+", s)


def names(ws):
    return [w for w in ws if w != "I" and w[0].isupper()]


def unique(ws):
    return list(dict.fromkeys(ws))


def main():
    p, = Path("/input").glob("*.in")
    d = json.loads(p.read_text(encoding="utf-8"))
    t = words(d["message"])
    s = {w.lower() for w in t if len(w) >= 3}
    r = []
    for line in d["history"]:
        if line.startswith("user:"):
            ws = words(line[5:])
            if any(len(w) >= 3 and w.lower() in s for w in ws):
                r.extend(names(ws))
    m = dict(happy="yay", sad="hug", tired="nap", anxious="calm",
             angry="vent", excited="hype", lonely="alone", bored="game")
    reply = d["name"] + ", " + " ".join([m[d["mood"]], *unique(r), "ok"])
    n = unique(names(t))
    if len(n) > 10:
        n = n[:9] + [" ".join(n[9:])]
    o = Path("/output")
    o.mkdir(parents=True, exist_ok=True)
    (o / (p.stem + ".out")).write_text(
        json.dumps(dict(reply=reply, remember=n), ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
