import os

readme_path = 'C:/Users/ishan/Documents/Projects/Awesome-Neuro-Symbolic-AI/README.md'
with open(readme_path, 'r', encoding='utf-8') as f:
    content = f.read()

target = 'alt="Discord" /></a>'
replacement = 'alt="Discord" /></a><a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>'

if target in content:
    content = content.replace(target, replacement)
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(content)
