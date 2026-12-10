# -*- coding: utf-8 -*-
import json
import sys

log_path = 'C:/Users/guile/.gemini/antigravity/brain/32c1cde0-7679-4334-92ef-6958cb1d4987/.system_generated/logs/transcript.jsonl'
with open(log_path, 'r', encoding='utf-8') as f:
    for line in f:
        obj = json.loads(line)
        content = obj.get('content', '') or ''
        if 'レンレン' in content or '37' in content or '龍泉寺' in content:
            s = obj.get('source', '')
            t = obj.get('type', '')
            idx = obj.get('step_index', '')
            if s == 'USER_EXPLICIT':
                print(f"Step {idx} USER: {content}")
