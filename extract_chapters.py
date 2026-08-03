#!/usr/bin/env python3
"""提取正文章节内容"""
import re, json, os

PROJ = "/Users/camac/www/vipassana"

with open('/Users/camac/Library/Mobile Documents/iCloud~md~obsidian/Documents/uuunit/AI-Hermes/读书笔记/内观-葛印卡的解脱之道.md') as f:
    content = f.read()

# Extract all sections
sections = []
current_id = None
current_lines = []
current_title = ''

for line in content.split('\n'):
    m = re.match(r'### ([\d]+)-([\d]+) (.*?) — (.+)', line)
    if m:
        if current_id:
            sections.append({'id': current_id, 'title': current_title, 'text': current_lines})
        ch = int(m.group(1))
        sec = int(m.group(2))
        part = m.group(3).strip()
        title = m.group(4).strip()
        current_id = f'{ch}-{sec}'
        current_title = f'{part} · {title}'
        current_lines = []
    elif current_id and line.strip().startswith('> '):
        current_lines.append(line.strip()[2:])
    elif current_id and line.strip() == '>':
        current_lines.append('')
if current_id:
    sections.append({'id': current_id, 'title': current_title, 'text': current_lines})

# Save each chapter
chapters = {}
for s in sections:
    ch = s['id'].split('-')[0]
    chapters.setdefault(ch, []).append(s)

for ch, segs in chapters.items():
    with open(f'{PROJ}/ch{ch}.json', 'w') as f:
        json.dump(segs, f, ensure_ascii=False, indent=2)
    print(f'ch{ch}.json: {len(segs)} 段')

print(f'\n总计: {len(sections)} 段')