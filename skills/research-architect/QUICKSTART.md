# Quick Start Guide

Get the Research Architect skill running in 5 minutes.

---

## 1. Install (30 seconds)

```bash
# Copy skill to Claude Code
cp -r research-architect ~/.claude/skills/

# Install dependencies
cd ~/.claude/skills/research-architect/scripts
pip install docling

# Verify installation
python parser.py --version
```

**Expected output**: `Research Paper Parser v1.0 (Docling-powered)`

✅ If you see this, installation successful!

---

## 2. Test Parser (30 seconds)

Create a simple test file:

```bash
cd ~/Desktop
cat > test_paper.txt << 'EOF'
# Simple Test Paper

## Abstract
Testing the Research Architect parser.

## Method
We use a linear model:
$$y = wx + b$$

where $w$ is the weight and $b$ is the bias.

## Hyperparameters
- Learning rate: 0.001
- Batch size: 32
EOF

# Test the parser
python ~/.claude/skills/research-architect/scripts/parser.py test_paper.txt
```

**Expected**: Should print the Markdown with the equation preserved.

✅ If you see `$$y = wx + b$$` in the output, parser is working!

---

## 3. Use with Claude Code (2 minutes)

```bash
# Navigate to your project or a test directory
cd ~/Desktop

# Download a sample paper (optional)
curl -o transformer.pdf https://arxiv.org/pdf/1706.03762.pdf

# Start Claude Code
claude
```

**In Claude Code, type**:
```
Analyze transformer.pdf and create an implementation plan
```

**What happens**:
1. Claude recognizes the research-architect skill
2. Locates transformer.pdf
3. Parses it with Docling (extracts equations, tables)
4. Analyzes the content
5. Generates Research.md in the current directory

**Check the output**:
```bash
ls -lh Research.md
cat Research.md | head -50
```

✅ If you see a comprehensive plan with LaTeX equations and no Python code, success!

---

## 4. Verify Output Quality

**Research.md should have**:

✅ 12 main sections
✅ LaTeX equations (look for `$$` or `$`)
✅ Markdown tables (look for `|` characters)
✅ Step-by-step implementation plan (6 phases)
✅ NO Python code blocks (only specifications)
✅ Flagged ambiguities (if any)

**Example section**:
```markdown
## 2. Mathematical & Theoretical Foundations

**Scaled Dot-Product Attention**:
$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

where:
- $Q$: Query matrix of shape $(n, d_k)$
- $K$: Key matrix of shape $(m, d_k)$
- $V$: Value matrix of shape $(m, d_v)$
- $d_k$: Dimension of keys (used for scaling)
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'docling'"

```bash
pip install docling
# If that fails, try:
pip install --user docling
```

### "File not found"

Use absolute path:
```bash
python parser.py /absolute/path/to/paper.pdf
```

Or navigate to the paper's directory first:
```bash
cd /path/to/papers
python ~/.claude/skills/research-architect/scripts/parser.py paper.pdf
```

### "Skill not recognized by Claude"

1. Check skill location:
   ```bash
   ls ~/.claude/skills/research-architect/SKILL.md
   ```

2. Restart Claude Code:
   ```bash
   # Exit Claude, then:
   claude
   ```

3. Try explicit command:
   ```
   Use the research-architect skill to analyze paper.pdf
   ```

### "Empty or garbled output"

Likely a scanned PDF (image-based). Solutions:

1. Get text-based version (from arXiv source)
2. Enable OCR:
   ```bash
   pip install docling[ocr]
   ```

---

## Next Steps

✅ **Works? Great!** Now try with your own papers:
- Research papers you want to reproduce
- Baseline models for your project
- Complex architectures to understand

📘 **Want to learn more?**
- README.md - Full user guide
- INSTALLATION_GUIDE.md - Detailed setup
- ARCHITECTURE.md - Technical deep dive

🛠️ **Want to customize?**
- Edit `templates/Research_Template.md` for your output format
- Modify `SKILL.md` for domain-specific expertise
- Extend `scripts/parser.py` for additional features

---

## Example: Full Workflow

```bash
# 1. Get a paper
cd ~/Desktop/research-project
curl -o attention_paper.pdf https://arxiv.org/pdf/1706.03762.pdf

# 2. Start Claude Code
claude

# 3. In Claude, type:
"Read attention_paper.pdf and create a detailed implementation plan"

# 4. Wait ~30 seconds

# 5. Review the plan
cat Research.md

# 6. Start implementing
# You can now ask Claude:
"Implement Phase 1 from Research.md"
```

---

**That's it! You're ready to transform research papers into precision plans.** 🎯

For issues or questions, see:
- INSTALLATION_GUIDE.md (troubleshooting)
- README.md (full documentation)
- ARCHITECTURE.md (technical details)
