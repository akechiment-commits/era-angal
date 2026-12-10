import json

transcript_path = r'C:\Users\guile\.gemini\antigravity\brain\32c1cde0-7679-4334-92ef-6958cb1d4987\.system_generated\logs\transcript.jsonl'
with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

out = []
for i in range(12665, min(12700, len(lines))):
    obj = json.loads(lines[i])
    role = obj.get('source', '')
    step_type = obj.get('type', '')
    content = obj.get('content', '')
    if step_type in ['USER_INPUT', 'PLANNER_RESPONSE']:
        out.append(f'=== Step {i} [{role}] [{step_type}] ===\n{str(content)[:1500]}\n')

with open('scratch/transcript_detail2.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
