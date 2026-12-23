"""AI4B classroom PK. Only run your own reviewed strategy. No sandbox."""
import argparse, hashlib, json, math, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent
out = root / "02_outputs" / "pk"
work = root / "challenge_strategy.py"
frozen = out / "frozen.py"

def digest(code):
    return hashlib.sha256(code).hexdigest()

def save(path, data):
    with path.open("xb") as file:
        file.write(data)

def test(code, seed):
    import run
    ns = {"__name__": "student"}
    exec(compile(code, "challenge_strategy.py", "exec"), ns)
    start = json.loads((root/"01_materials/starts.json").read_text())[seed]
    data = run.load()
    if "propose" not in ns:
        run.score = ns["score"]
        rows, best, over = run.play(argparse.Namespace(seed=seed, limit=20, budget=20), "mine", data, start)
        rows = [r[:7] for r in rows]
    else:
        history, rows = [], []
        remaining = dict(zip(run.X, range(len(run.X))))
        for k in range(20):
            x = run.X[start[k]] if k < 5 else tuple(ns["propose"](tuple(history), tuple(remaining), 20-k))
            if x not in remaining:
                sys.exit("Invalid or repeated protocol: " + str(x))
            t, h = data[remaining.pop(x)]
            history.append((x, t, h))
            rows.append([k+1, *x, t, h])
    valid = [r for r in rows if r[6] <= 20]
    best = min(valid, key=lambda r:r[5])
    print("seed %d  %.3f min  over %d  first #%d" % (seed, best[5], 20-len(valid), best[0]))
    return rows

def rank(record):
    seeds, runs = record["seeds"], record["runs"]
    if len(runs) != 3 or len(seeds) != 3 or len(set(seeds)) != 3 or not all(type(s) is int and 20<=s<=99 for s in seeds):
        sys.exit("Invalid seeds")
    if not re.fullmatch("[A-Za-z0-9_-]{1,24}", record["team"]):
        sys.exit("Invalid team")
    times, over, first = [], 0, 0
    for rows in runs:
        if len(rows)!=20 or len({tuple(r[1:5]) for r in rows})!=20:
            sys.exit("Invalid budget")
        if any(len(r)!=7 or r[0]!=i or not all(math.isfinite(x) for x in r) for i,r in enumerate(rows,1)):
            sys.exit("Invalid rows")
        valid = [r for r in rows if r[6]<=20]
        best = min(valid, key=lambda r:r[5])
        times.append(best[5])
        over += 20-len(valid)
        first += best[0]
    return (round(sum(times)/3, 4), over, first)

def board(files):
    entries, teams, starts = [], set(), None
    for path in files:
        record = json.loads(Path(path).read_text(encoding="utf8"))
        key = rank(record)
        team = record["team"]
        init = (record["seeds"], [r[:5] for r in record["runs"]])
        if team in teams or (starts is not None and starts != init):
            sys.exit("Duplicate team or inconsistent starting points")
        teams.add(team)
        starts = init
        entries.append((key, team))
    print("Rank Team Mean_min Over_total First_total")
    prev = None
    for i,(key,team) in enumerate(sorted(entries),1):
        if key != prev:
            place = i
        print(place, team, "%.4f" % key[0], *key[1:])
        prev = key

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["init","try","freeze","final","board"])
    ap.add_argument("args", nargs="*")
    a = ap.parse_args()
    if a.action=="board" and a.args:
        return board(a.args)
    out.mkdir(exist_ok=True, parents=True)
    if a.action=="init":
        save(work, (root/"02_outputs/modelB_s0_K20_n20/strategy_snapshot.py").read_bytes())
        print(work)
    elif a.action=="try" and not frozen.exists():
        code = work.read_bytes()
        for seed in [0,7]:
            rows = test(code,seed)
            print(json.dumps(rows))
    elif a.action=="freeze":
        code = work.read_bytes()
        compile(code,str(work),"exec")
        save(frozen, code)
        print("SHA256",digest(code))
    elif a.action=="final" and len(a.args)==4:
        team, *seeds = a.args
        seeds = list(map(int,seeds))
        if not re.fullmatch("[A-Za-z0-9_-]{1,24}", team) or len(set(seeds))!=3 or not all(20<=s<=99 for s in seeds):
            ap.error("Use a team ID and three distinct seeds 20..99")
        if list(out.glob("PK_*.json")):
            sys.exit("Already submitted")
        code = frozen.read_bytes()
        record = dict(team=team, seeds=seeds, sha256=digest(code), runs=[test(code,s) for s in seeds])
        path = out/("PK_"+team+".json")
        rank(record)
        save(path,json.dumps(record).encode())
        board([path])
        print(path)
    else:
        ap.error("Check arguments or frozen state")

if __name__ == "__main__":
    main()
