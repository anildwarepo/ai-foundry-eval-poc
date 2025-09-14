import json, sys, pathlib
import os

inp = os.path.join("data_folder", "gpt-4-turbo-aml-results.jsonl")
out = os.path.join("data_folder", "gpt-4-turbo-aml-results-clean.jsonl")

with open(inp, "r", encoding="utf-8") as fin, open(out, "w", encoding="utf-8") as fout:
    for line in fin:
        row = json.loads(line)
        ctx = row.get("context")
        if isinstance(ctx, list):
            # choose one element or join; here we pick the first non-empty string
            gt = next((s for s in ctx if isinstance(s, str) and s.strip()), "")
        elif isinstance(ctx, str):
            gt = ctx
        else:
            gt = ""
        row["ground_truth"] = gt
        fout.write(json.dumps(row, ensure_ascii=False) + "\n")

print("Wrote", out)