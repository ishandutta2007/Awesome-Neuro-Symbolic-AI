import os
import re

readme_path = 'C:/Users/ishan/Documents/Projects/Awesome-Neuro-Symbolic-AI/README.md'
with open(readme_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Add banner at top below first line if not already there
if "banner.svg" not in content:
    content = content.replace("# Awesome-Neuro-Symbolic-AI", "# Awesome-Neuro-Symbolic-AI\n\n![Banner](assets/banner.svg)")

# Replace headers with emojis
content = content.replace("## Neuro-Symbolic AI: History, Progression, Variants, & Applications", "## 🧠 Neuro-Symbolic AI: History, Progression, Variants, & Applications")
content = content.replace("## 1. The Macro Chronological Evolution", "## ⏳ 1. The Macro Chronological Evolution")
content = content.replace("## 2. Core Functional & Structural Variants", "## 🧬 2. Core Functional & Structural Variants")
content = content.replace("## 3. The Neuro-Symbolic Verification Matrix", "## 🛡️ 3. The Neuro-Symbolic Verification Matrix")
content = content.replace("## 4. Production Engineering Challenges & Cluster Mitigations", "## ⚙️ 4. Production Engineering Challenges & Cluster Mitigations")
content = content.replace("## 5. Frontier Real-World AI Infrastructure Applications", "## 🚀 5. Frontier Real-World AI Infrastructure Applications")
content = content.replace("## References", "## 📚 References")

with open(readme_path, 'w', encoding='utf-8') as f:
    f.write(content)
