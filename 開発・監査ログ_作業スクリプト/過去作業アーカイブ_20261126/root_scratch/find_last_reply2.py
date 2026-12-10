import json

transcript_path = r'C:\Users\guile\.gemini\antigravity\brain\32c1cde0-7679-4334-92ef-6958cb1d4987\.system_generated\logs\transcript.jsonl'
with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

out = []
for i in range(12690, min(12730, len(lines))):
    obj = json.loads(lines[i])
    c = obj.get('content', '')
    if c and not obj.get('tool_calls'):
        out.append(f'=== Step {i} ===\n{c}\n')

with open('scratch/last_reply2.txt', 'w', encoding='utf-8') as f:
    f.write(''.join(out))
