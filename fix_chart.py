import os

readme_path = 'C:/Users/ishan/Documents/Projects/Awesome-Neuro-Symbolic-AI/README.md'
with open(readme_path, 'r', encoding='utf-8') as f:
    content = f.read()

new_content = content.replace("chartrepos", "chart?repos")

with open(readme_path, 'w', encoding='utf-8') as f:
    f.write(new_content)
