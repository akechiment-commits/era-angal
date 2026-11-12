import json

transcript_path = r'C:\Users\guile\.gemini\antigravity\brain\32c1cde0-7679-4334-92ef-6958cb1d4987\.system_generated\logs\transcript.jsonl'
with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

out = []
for i, line in enumerate(lines[-30:]):
    obj = json.loads(line)
    role = obj.get('source', '')
    step_type = obj.get('type', '')
    content = obj.get('content', '')
    if isinstance(content, str):
        content_preview = content[:300].replace('\n', ' ')
    else:
        content_preview = str(content)[:300]
    out.append(f'Step {i}: [{role}] [{step_type}] {content_preview}')

with open('scratch/transcript_recent.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
