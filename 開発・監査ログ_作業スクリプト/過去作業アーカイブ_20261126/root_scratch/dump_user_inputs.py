import json

transcript_path = r'C:\Users\guile\.gemini\antigravity\brain\32c1cde0-7679-4334-92ef-6958cb1d4987\.system_generated\logs\transcript.jsonl'
with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

user_inputs = []
for i, line in enumerate(lines):
    obj = json.loads(line)
    if obj.get('source') == 'USER_EXPLICIT' or obj.get('type') == 'USER_INPUT':
        user_inputs.append((i, obj.get('content', '')))

with open('scratch/all_user_inputs.txt', 'w', encoding='utf-8') as f:
    for idx, content in user_inputs[-15:]:
        f.write(f'=== Index {idx} ===\n{content}\n\n')
