"""Which blocks are a short walk from a park?."""

from collections import defaultdict
from heapq import heappop, heappush
from math import inf, isfinite


def measure(data, links):
    graph = defaultdict(list)
    for u,v,length in links:
        if not 0<length<inf:
            raise ValueError("Check walking distance")
        graph[u].append((v,length))
        graph[v].append((u,length))
    dist,queue = {},[]
    for name in sorted(data["gates"]):
        heappush(queue,(0,name,name))
    while queue:
        length,gate,node=heappop(queue)
        if node in dist:
            continue
        dist[node]=(length,gate)
        for nxt,cost in graph[node]:
            if nxt not in dist:
                heappush(queue,(length+cost,gate,nxt))
    total=sum(data["population"].values())
    if total<=0 or any(type(n)!=int or n<0 for n in data["population"].values()):
        raise ValueError("Check population counts")
    served,rows=0,{}
    for block,people in data["population"].items():
        length,gate=dist.get(block,(inf,None))
        near=length<=data["limit_m"]
        rows[block]={"gate":gate,"meters":length if isfinite(length) else None,"served":near}
        if near:
            served+=people
    return dict(blocks=rows,served=served,coverage=round(served/total,4))


def analyze(data):
    if not 0<=data["limit_m"]<inf:
        raise ValueError("Invalid distance limit")
    base=measure(data,data["links"])
    added=measure(data,data["links"]+data["proposal"])
    return {"current":base,"proposal":added,"additional_residents":added["served"]-base["served"]}

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
