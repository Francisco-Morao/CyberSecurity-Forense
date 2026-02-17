#!/usr/bin/env python3
"""
read_chatgpt_responses.py

Lê um ficheiro de event-stream (capturado do ChatGPT / SSE),
reconstrói o texto completo (juntando todos os fragmentos 'event: delta')
e grava num .txt com quebras de linha reais.

Uso:
  python reconstruct_sse_to_txt_only.py events_stream.txt --out respostas.txt
"""
import argparse
import json
import re
from collections import defaultdict

DATA_RE = re.compile(r'^\s*data:\s*(.*)$')

def parse_line(line):
    m = DATA_RE.match(line)
    if not m:
        return None
    txt = m.group(1).strip()
    if (txt.startswith('"') and txt.endswith('"')) or (txt.startswith("'") and txt.endswith("'")):
        try:
            txt = json.loads(txt)
        except Exception:
            txt = txt[1:-1]
    return txt

def safe_json_load(s):
    try:
        return json.loads(s)
    except Exception:
        s_strip = s.strip()
        i = s_strip.find('{')
        j = s_strip.rfind('}')
        if i != -1 and j != -1 and j > i:
            try:
                return json.loads(s_strip[i:j+1])
            except Exception:
                pass
        i = s_strip.find('[')
        j = s_strip.rfind(']')
        if i != -1 and j != -1 and j > i:
            try:
                return json.loads(s_strip[i:j+1])
            except Exception:
                pass
    return None

def main():
    parser = argparse.ArgumentParser(description="Extrai apenas o texto das respostas do ChatGPT (SSE → TXT)")
    parser.add_argument("infile", help="Ficheiro com o conteúdo SSE (event-stream)")
    parser.add_argument("--out", default="respostas.txt", help="Nome do ficheiro de saída (TXT)")
    parser.add_argument("--roles", nargs="*", help="Filtrar por roles (ex: assistant user)")
    args = parser.parse_args()

    conversations = defaultdict(lambda: defaultdict(lambda: {"author": None, "parts": []}))
    message_order = defaultdict(list)

    with open(args.infile, "r", encoding="utf-8", errors="ignore") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            parsed = parse_line(line)
            if parsed is None:
                continue
            j = safe_json_load(parsed) if isinstance(parsed, str) else parsed
            if j is None:
                continue

            conv_id = j.get("conversation_id") if isinstance(j, dict) else None

            if isinstance(j, dict) and "v" in j and isinstance(j["v"], dict) and "message" in j["v"]:
                msg = j["v"]["message"]
                mid = msg.get("id")
                if not mid:
                    continue
                conv = conv_id or "unknown"
                entry = conversations[conv][mid]
                entry["author"] = msg.get("author", {}).get("role") or entry["author"]
                parts = msg.get("content", {}).get("parts") or []
                if parts:
                    entry["parts"] = parts[:]
                ts = msg.get("create_time") or 0
                message_order[conv].append((ts, mid))

            elif isinstance(j, dict) and j.get("o") == "patch" and isinstance(j.get("v"), list):
                ops = j["v"]
                conv = conv_id or "unknown"
                last_mid = None
                if message_order[conv]:
                    last_mid = sorted(message_order[conv], key=lambda x: x[0])[-1][1]
                for op in ops:
                    path = op.get("p", "")
                    if "content/parts" in path and op.get("o") == "append":
                        val = op.get("v", "")
                        if last_mid is None:
                            last_mid = "_temp"
                        conversations[conv][last_mid]["parts"].append(val)

            elif isinstance(j, dict) and "v" in j and isinstance(j["v"], list):
                ops = j["v"]
                conv = conv_id or "unknown"
                last_mid = None
                if message_order[conv]:
                    last_mid = sorted(message_order[conv], key=lambda x: x[0])[-1][1]
                for op in ops:
                    path = op.get("p", "")
                    if "content/parts" in path and op.get("o") == "append":
                        val = op.get("v", "")
                        if last_mid is None:
                            last_mid = "_temp"
                        conversations[conv][last_mid]["parts"].append(val)

    with open(args.out, "w", encoding="utf-8") as out:
        for conv_id, msgs in conversations.items():
            sorted_msgs = sorted(msgs.items(), key=lambda x: x[1].get("create_time") or 0)
            for mid, entry in sorted_msgs:
                role = entry.get("author")
                if args.roles and role not in args.roles:
                    continue
                text = "".join(entry.get("parts", []))
                # converter "\n" literais em quebras reais
                if "\\n" in text and "\n" not in text:
                    try:
                        text = text.encode("utf-8").decode("unicode_escape")
                    except Exception:
                        pass
                out.write(text.strip() + "\n\n")

    print(f"Texto extraído para: {args.out}")

if __name__ == "__main__":
    main()
