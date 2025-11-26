# Research Architect Installation & Verification Guide

Complete step-by-step installation and testing instructions for the Research Architect skill.

---

## Prerequisites Checklist

Before installing, ensure you have:

- [ ] **Python 3.8+** installed (`python --version`)
- [ ] **pip** package manager (`pip --version`)
- [ ] **Claude Code CLI** installed and working (`claude --version`)
- [ ] **8GB+ RAM** (recommended for document processing)
- [ ] **Internet connection** (for downloading dependencies)

---

## Installation Steps

### Step 1: Copy Skill to Claude Code

Choose one installation method:

#### Option A: Global Installation (Recommended)

```bash
# Create skills directory if it doesn't exist
mkdir -p ~/.claude/skills

# Copy the research-architect skill
cp -r research-architect ~/.claude/skills/

# Verify copy
ls -la ~/.claude/skills/research-architect
```

**Expected output**: Should show SKILL.md, scripts/, templates/, README.md

#### Option B: Project-Local Installation

```bash
# Navigate to your project
cd /path/to/your/project

# Create project-local skills directory
mkdir -p .claude/skills

# Copy the skill
cp -r /path/to/research-architect .claude/skills/

# Verify
ls -la .claude/skills/research-architect
```

---

### Step 2: Install Python Dependencies

```bash
# Navigate to the scripts directory
cd ~/.claude/skills/research-architect/scripts

# Upgrade pip (recommended)
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt
```

**Expected output**:
```
Collecting docling>=2.0.0
  Downloading docling-2.x.x-py3-none-any.whl
...
Successfully installed docling-2.x.x [and dependencies]
```

**If you encounter errors**:

```bash
# Try with --user flag (no admin required)
pip install --user -r requirements.txt

# Or create a virtual environment first
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

### Step 3: Verify Parser Installation

Test the parser script directly:

```bash
# Make parser executable (Unix/Mac)
chmod +x parser.py

# Test version command
python parser.py --version
```

**Expected output**:
```
Research Paper Parser v1.0 (Docling-powered)
```

**If this works**: ✅ Installation successful!

**If you see errors**: Check troubleshooting section below.

---

## Verification Tests

### Test 1: Parser Help Command

```bash
python parser.py --help
```

**Expected**: Should display usage instructions with examples.

---

### Test 2: Parser with Sample Text File

Create a simple test file:

```bash
# Create a test document
cat > test_paper.txt << 'EOF'
# Test Research Paper

## Abstract
This is a test paper for verifying the Research Architect skill.

## Method
We use a simple linear model:
$$y = wx + b$$

where $w$ is weight and $b$ is bias.

## Hyperparameters
- Learning rate: 0.001
- Batch size: 32
EOF

# Parse it
python parser.py test_paper.txt
```

**Expected output**: Should print the Markdown content with the equation preserved.

**If this works**: ✅ Parser is functioning correctly!

---

### Test 3: Verify Docling Import

```bash
python -c "from docling.document_converter import DocumentConverter; print('Docling import successful')"
```

**Expected output**: `Docling import successful`

---

### Test 4: Check Claude Code Skill Recognition

```bash
# Navigate to a project directory
cd ~/Desktop/test_project

# Start Claude Code in test mode
claude doctor
```

**Look for**: Claude should detect custom skills in its configuration check.

---

## Testing with a Real Paper

### Download a Sample Paper

```bash
# Create a test directory
mkdir -p ~/Desktop/research-test
cd ~/Desktop/research-test

# Download a sample paper from arXiv (example: Attention Is All You Need)
# Option 1: Using curl
curl -o attention_paper.pdf https://arxiv.org/pdf/1706.03762.pdf

# Option 2: Using wget
wget https://arxiv.org/pdf/1706.03762.pdf -O attention_paper.pdf
```

---

### Test Parser with Real PDF

```bash
cd ~/.claude/skills/research-architect/scripts

python parser.py ~/Desktop/research-test/attention_paper.pdf --verbose
```

**Expected behavior**:
1. Shows processing logs (if --verbose)
2. Outputs Markdown with sections, equations, and tables
3. Equations appear in LaTeX format: `$$...$$`
4. Tables appear in Markdown table format

**Success indicators**:
- [ ] Output contains paper sections (Abstract, Introduction, etc.)
- [ ] Mathematical equations are in LaTeX (look for `$$` or `$`)
- [ ] No error messages
- [ ] Output length is substantial (several thousand characters)

---

### Test Full Workflow with Claude Code

```bash
# Navigate to your test directory
cd ~/Desktop/research-test

# Start Claude Code
claude
```

**In Claude Code, type**:
```
Analyze attention_paper.pdf and create an implementation plan
```

**Expected behavior**:
1. Claude recognizes the research-architect skill
2. Executes the parser on attention_paper.pdf
3. Analyzes the parsed content
4. Generates Research.md in the current directory
5. Reports completion with summary

**Verify output**:
```bash
# Check that Research.md was created
ls -lh Research.md

# Preview the file
head -50 Research.md
```

**Success criteria**:
- [ ] Research.md exists and is substantial (>10KB)
- [ ] Contains all template sections (1-12)
- [ ] Has LaTeX equations with variable definitions
- [ ] Includes hyperparameter tables
- [ ] Has step-by-step implementation plan
- [ ] No Python code blocks (only specifications)

---

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'docling'`

**Cause**: Dependencies not installed or wrong Python environment.

**Solution 1**: Reinstall dependencies
```bash
cd ~/.claude/skills/research-architect/scripts
pip install -r requirements.txt
```

**Solution 2**: Check Python path
```bash
which python
pip show docling
```
Ensure pip is installing to the same Python that's running the script.

**Solution 3**: Use explicit Python path
```bash
python3 -m pip install -r requirements.txt
python3 parser.py --version
```

---

### Issue: `FileNotFoundError: Document not found`

**Cause**: File path is incorrect.

**Solution**: Use absolute paths
```bash
# Instead of: python parser.py paper.pdf
python parser.py /absolute/path/to/paper.pdf

# Or navigate to the document directory first
cd /path/to/papers
python ~/.claude/skills/research-architect/scripts/parser.py paper.pdf
```

---

### Issue: Parser produces empty or garbled output

**Cause 1**: Scanned PDF (image-based, not text-based)

**Solution**:
```bash
# Check if PDF is text-based
pdftotext paper.pdf - | head

# If garbled, try OCR-enabled parsing
pip install docling[ocr]
```

**Cause 2**: Encrypted or password-protected PDF

**Solution**: Remove password protection first using external tools.

**Cause 3**: Corrupted PDF

**Solution**: Re-download from source (e.g., arXiv, publisher website).

---

### Issue: Claude Code doesn't recognize the skill

**Check 1**: Skill location
```bash
ls ~/.claude/skills/research-architect/SKILL.md
```
Must be in the correct directory.

**Check 2**: SKILL.md format
```bash
head -20 ~/.claude/skills/research-architect/SKILL.md
```
Should start with YAML frontmatter (---).

**Check 3**: Claude Code version
```bash
claude --version
```
Ensure you have a version that supports custom skills (check official docs).

**Solution**: Restart Claude Code
```bash
# Exit any running Claude sessions
# Then start fresh
claude
```

---

### Issue: "Permission denied" when running parser.py

**Cause**: Script not executable.

**Solution**:
```bash
chmod +x ~/.claude/skills/research-architect/scripts/parser.py
```

---

### Issue: Out of memory errors

**Cause**: Very large PDFs or insufficient RAM.

**Solution 1**: Process smaller sections
- Extract specific pages from PDF first using external tools

**Solution 2**: Close other applications
- Free up RAM before processing

**Solution 3**: Use a machine with more RAM
- Minimum 8GB recommended for large papers

---

## Performance Benchmarks

Expected processing times on modern hardware:

| Paper Size | Processing Time | Output Size |
|------------|----------------|-------------|
| 10 pages | 5-15 seconds | ~5-10KB MD |
| 25 pages | 15-30 seconds | ~15-25KB MD |
| 50 pages | 30-60 seconds | ~30-50KB MD |
| 100+ pages | 1-3 minutes | ~50-100KB MD |

*Times vary based on PDF complexity (equations, tables, images)*

---

## Validation Checklist

Before using in production, verify:

- [ ] ✅ Parser runs without errors on test files
- [ ] ✅ LaTeX equations are extracted correctly
- [ ] ✅ Tables are formatted as Markdown tables
- [ ] ✅ Claude Code recognizes the skill
- [ ] ✅ Research.md is generated with all sections
- [ ] ✅ No Python code appears in Research.md (only specs)
- [ ] ✅ Hyperparameters from paper appear in Research.md
- [ ] ✅ Mathematical notation is preserved accurately

---

## Next Steps After Installation

1. **Bookmark key files**:
   - SKILL.md → Agent behavior reference
   - Research_Template.md → Output structure
   - README.md → Usage guide

2. **Test with your own papers**:
   - Start with a simple 10-page paper
   - Verify all details are captured
   - Adjust template if needed for your domain

3. **Integrate into workflow**:
   - Use for paper reproduction projects
   - Create baseline implementations
   - Generate documentation for team onboarding

4. **Customize if needed**:
   - Edit SKILL.md for domain-specific expertise
   - Modify Research_Template.md for your output format
   - Extend parser.py for additional features

---

## Getting Help

If issues persist after troubleshooting:

1. **Check Docling documentation**: [docling-project.github.io](https://docling-project.github.io/docling/)
2. **Review Claude Code docs**: [code.claude.com/docs](https://code.claude.com/docs)
3. **Verify Python environment**: Ensure Python 3.8+ and compatible pip
4. **Test with minimal example**: Use test_paper.txt from Test 2 above

---

## Uninstallation

To remove the skill:

```bash
# Remove the skill directory
rm -rf ~/.claude/skills/research-architect

# Uninstall dependencies (optional, if not used elsewhere)
pip uninstall docling

# Verify removal
ls ~/.claude/skills/
```

---

**Installation complete!** You're ready to transform research papers into precision implementation plans. 🚀
