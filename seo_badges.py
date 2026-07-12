import os

readme_path = 'C:/Users/ishan/Documents/Projects/Awesome-Neuro-Symbolic-AI/README.md'
with open(readme_path, 'r', encoding='utf-8') as f:
    content = f.read()

# SEO description string
seo_description = """
<p align="center">
  <em>A curated list of awesome Neuro-Symbolic AI resources, frameworks, variants, and applications. Bridging connectionist deep learning and symbolic logic engines.</em>
</p>
"""

# Badges to add
badges = '<p align="center">\n<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>\n</p>'

# Insert after the banner
if "![Banner](assets/banner.svg)" in content:
    content = content.replace("![Banner](assets/banner.svg)", f"![Banner](assets/banner.svg)\n\n{badges}\n{seo_description}")

with open(readme_path, 'w', encoding='utf-8') as f:
    f.write(content)
