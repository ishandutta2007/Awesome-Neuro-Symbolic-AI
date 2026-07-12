import os

readme_path = 'C:/Users/ishan/Documents/Projects/Awesome-Neuro-Symbolic-AI/README.md'
with open(readme_path, 'r', encoding='utf-8') as f:
    content = f.read()

star_history = """
## 🌟 Star History
<div align="center">
<a href="https://www.star-history.com/?repos=ishandutta2007%2FAwesome-Neuro-Symbolic-AI&type=date&legend=bottom-right">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-Neuro-Symbolic-AI&type=date&theme=dark&legend=bottom-right" />
<source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-Neuro-Symbolic-AI&type=date&legend=bottom-right" />
<img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-Neuro-Symbolic-AI&type=date&legend=bottom-right" />
</picture>
</a>
</div>
"""

# Append just before the final Follow-Up Navigation Matrix or at the very end
if "***" in content:
    content = content.replace("***", f"{star_history}\n***")
else:
    content += "\n" + star_history

with open(readme_path, 'w', encoding='utf-8') as f:
    f.write(content)
