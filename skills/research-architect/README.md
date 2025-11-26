# Research Architect: Paper-to-Code Planning Agent

A Claude Code skill that transforms research papers into rigorous, implementable software specifications.

## Overview

The **Research Architect** is a specialized Claude Code sub-agent designed to bridge the gap between academic research and software implementation. Instead of generating code, it creates comprehensive architectural plans that enable precise, hallucination-free implementation by coding agents.

### What It Does

- **Ingests** research papers (PDF, DOCX, TXT) with high-fidelity parsing
- **Extracts** mathematical equations (as LaTeX), tables, hyperparameters, and architectural details
- **Synthesizes** structured implementation plans (Research.md) with:
  - Complete mathematical foundations
  - Layer-by-layer model architectures
  - Data pipeline specifications
  - Training configurations
  - Step-by-step implementation guides

### What It Doesn't Do

- ❌ Generate executable code (Python, C++, etc.)
- ❌ Implement the model (it only plans)
- ❌ Run experiments or train models

**Philosophy**: "I parse, I plan, I specify. I do not code."

---

## Key Features

✅ **High-Fidelity Parsing**: Uses IBM's Docling library to preserve equations and tables
✅ **Mathematical Precision**: All formulas in LaTeX with explicit variable definitions
✅ **Dependency-Aware Planning**: Implementation steps in correct execution order
✅ **Ambiguity Transparency**: Flags missing details and provides justified defaults
✅ **Zero Hallucination**: Only uses information explicitly present in the paper
✅ **Multi-Format Support**: PDF, DOCX, TXT documents

---

## Installation

### Prerequisites

- **Python**: 3.8 or higher
- **Claude Code**: Latest version with custom skills support
- **pip**: For installing dependencies

### Step 1: Install the Skill

Copy this directory to your Claude Code skills location:

```bash
# Option 1: Copy to global skills directory
cp -r research-architect ~/.claude/skills/

# Option 2: Copy to project-local skills directory
cp -r research-architect .claude/skills/
```

### Step 2: Install Dependencies

Navigate to the skill's scripts directory and install requirements:

```bash
cd ~/.claude/skills/research-architect/scripts
pip install -r requirements.txt
```

**Core Dependency**: The main requirement is `docling`, IBM's document intelligence library.

```bash
# Minimal installation
pip install docling

# Full installation with GPU acceleration (optional)
pip install docling torch torchvision
```

### Step 3: Verify Installation

Test the parser directly:

```bash
cd ~/.claude/skills/research-architect/scripts
python parser.py --version
```

Expected output: `Research Paper Parser v1.0 (Docling-powered)`

---

## Usage

### Basic Workflow

1. **Place your research paper** in your working directory (or note its path)
2. **Invoke Claude Code** and ask it to analyze the paper
3. **Review the generated `Research.md`** file
4. **Use the plan** to guide implementation (manually or via coding agents)

### Example Commands

```bash
# Start Claude Code in your project directory
claude

# Then use natural language to trigger the skill:
```

**User Input Examples**:
- "Analyze the DeepSeek-V3 paper and create an implementation plan"
- "Read `attention_paper.pdf` and plan a reproduction"
- "Create a Research.md for the Transformer architecture"
- "Parse this paper and give me implementation steps"

### What Happens

1. **Skill Activation**: Claude Code detects the intent and loads the Research Architect skill
2. **Document Discovery**: The agent finds your paper in the working directory
3. **Deep Parsing**: Executes `parser.py` with Docling to extract structured content
4. **Analysis**: Identifies equations, architectures, hyperparameters, and training details
5. **Plan Generation**: Creates `Research.md` following the comprehensive template
6. **Delivery**: Presents the plan for your review

---

## Output Structure

The generated `Research.md` file contains 12 comprehensive sections:

1. **Executive Summary**: High-level overview and scope
2. **Mathematical Foundations**: All equations with variable definitions
3. **Model Architecture**: Layer-by-layer specifications
4. **Data Pipeline**: Preprocessing, augmentation, loading details
5. **Training Configuration**: Optimizer, loss, hyperparameters
6. **Implementation Guide**: 6-phase step-by-step plan
7. **Hyperparameter Table**: Consolidated reference
8. **Ambiguities & Assumptions**: Missing details and inferred values
9. **Implementation Risks**: Potential issues and mitigations
10. **Next Steps**: Immediate actions and recommendations
11. **References**: Citations and resources
12. **Appendix**: Mathematical derivations (if needed)

---

## Advanced Usage

### Manual Parser Testing

You can run the parser independently for debugging:

```bash
cd scripts/
python parser.py ../path/to/paper.pdf --verbose
```

Options:
- `--verbose` or `-v`: Enable detailed logging
- `--version`: Show parser version

### Handling Large Papers

For papers >50 pages, the skill automatically focuses on implementation-critical sections:
- Abstract & Introduction (context)
- Method section (primary)
- Experiments (hyperparameters)
- Appendices (detailed configs)

Related Work and extensive literature reviews are skipped to optimize token usage.

### Scanned/Image-Based PDFs

If your PDF is scanned (not text-based), the parser may struggle. Solutions:

1. **Use text-based PDFs** when possible (download from arXiv source)
2. **Enable enhanced OCR** (requires additional dependencies):
   ```bash
   pip install docling[ocr]
   ```
3. **Convert to text** using external tools before analysis

---

## Architecture & Design

### Components

```
research-architect/
├── SKILL.md                    # Agent persona and workflow definition
├── scripts/
│   ├── parser.py              # Docling-powered document parser
│   └── requirements.txt       # Python dependencies
├── templates/
│   └── Research_Template.md  # Output structure template
└── README.md                  # This file
```

### Parser Pipeline (parser.py)

The parser is configured with three critical flags:

1. **`do_formula_enrichment = True`**: Extracts equations as LaTeX
2. **`do_table_structure = True`**: Preserves table row/column structure
3. **`do_code_enrichment = True`**: Identifies code snippets in papers

These ensure that mathematical and tabular content is captured with high fidelity.

### Agent Workflow (SKILL.md)

The agent follows a rigid 5-step process:

1. **Document Discovery**: Locate the target paper
2. **Deep Parsing**: Execute parser with Docling
3. **Systematic Analysis**: Extract equations, architectures, hyperparameters
4. **Plan Synthesis**: Populate Research_Template.md
5. **Quality Check**: Reflexive review before delivery

### No-Code Constraint

The agent is explicitly forbidden from generating executable code. This prevents:
- Hallucinated library functions
- Buggy implementations that propagate
- Confusion between planning and implementation phases

---

## Use Cases

### 1. Research Reproduction

**Scenario**: You want to reproduce a paper's results.

**Workflow**:
1. Feed the paper to Research Architect
2. Get a detailed Research.md with all hyperparameters
3. Follow the 6-phase implementation plan
4. Use the plan to guide a coding agent or your own implementation

**Benefit**: No missed details, no hallucinated configs.

### 2. Paper Understanding

**Scenario**: You need to deeply understand a complex architecture.

**Workflow**:
1. Analyze the paper with Research Architect
2. Review the Mathematical Foundations section
3. Study the layer-by-layer architecture breakdown
4. Use the plan as structured documentation

**Benefit**: Structured understanding with mathematical precision.

### 3. Baseline Implementations

**Scenario**: Building baselines for a research project.

**Workflow**:
1. Gather 3-5 baseline papers
2. Generate Research.md for each
3. Compare architectures and hyperparameters
4. Implement systematically

**Benefit**: Consistent, comparable implementations.

### 4. Team Knowledge Transfer

**Scenario**: Onboarding team members to a complex model.

**Workflow**:
1. Generate Research.md for the model's paper
2. Share as onboarding documentation
3. Team uses it as implementation reference

**Benefit**: Single source of truth with complete details.

---

## Troubleshooting

### Issue: "Docling library not found"

**Solution**:
```bash
pip install docling
```

### Issue: "Parser produced empty output"

**Causes**:
- Scanned/image-based PDF (poor OCR quality)
- Encrypted or corrupted PDF
- Unsupported PDF structure

**Solutions**:
1. Try a text-based version of the PDF (arXiv source)
2. Enable OCR mode: `pip install docling[ocr]`
3. Convert to DOCX using external tools

### Issue: "Skill not activating"

**Check**:
1. Skill is in correct directory: `~/.claude/skills/research-architect/`
2. SKILL.md has correct YAML frontmatter
3. Claude Code is latest version
4. Try explicit command: `/skill research-architect`

### Issue: "Missing hyperparameters in Research.md"

**Explanation**: The paper may not specify all details.

**Check**:
- Research.md Section 8: "Ambiguities & Assumptions"
- Inferred values are marked explicitly
- Contact authors for clarification if critical

---

## Limitations

### Current Limitations

1. **Visual Diagrams**: Cannot "see" architecture diagrams (text-only analysis)
   - **Mitigation**: Use diagram captions and descriptions

2. **Very Large Papers**: Token limits for >100 page documents
   - **Mitigation**: Selective section parsing (Method, Experiments)

3. **Audio/Video**: Cannot process multimedia content
   - **Mitigation**: Use accompanying papers or transcripts

4. **Multi-Paper Synthesis**: Currently single-paper focused
   - **Future**: Planned support for comparative analysis

### Known Edge Cases

- **Tables spanning multiple pages**: May be split incorrectly
- **Highly visual papers**: (e.g., computer vision with many diagrams) lose visual context
- **Non-English papers**: Parser supports multilingual, but quality varies

---

## Contributing & Customization

### Customizing the Template

Edit `templates/Research_Template.md` to adjust output structure:
- Add domain-specific sections (e.g., "RL Environment Setup")
- Modify section ordering
- Include additional analysis dimensions

### Extending the Parser

Modify `scripts/parser.py` to:
- Add custom preprocessing
- Enable/disable specific Docling features
- Integrate additional parsing libraries

### Improving the Agent Persona

Edit `SKILL.md` to:
- Adjust analysis depth
- Add domain expertise (e.g., NLP-specific instructions)
- Modify output verbosity

---

## Citation & Attribution

### This Skill

```bibtex
@software{research_architect_2025,
  title = {Research Architect: Paper-to-Code Planning Agent for Claude Code},
  author = {Claude Code Community},
  year = {2025},
  note = {Based on the Paper2Code framework and Docling library}
}
```

### Core Technologies

- **Docling**: IBM Research's document intelligence library
  - Paper: [Docling Technical Report](https://github.com/docling-project/docling)
- **Claude Code**: Anthropic's agentic coding assistant
  - Docs: [code.claude.com](https://code.claude.com)

### Inspired By

- **Paper2Code Framework**: Automating code generation from ML papers
  - Repository: [going-doer/Paper2Code](https://github.com/going-doer/Paper2Code)

---

## License

This skill is provided as-is for research and educational purposes. Dependencies (Docling, Claude Code) have their own licenses.

---

## Support & Community

### Getting Help

1. **Check this README** for common issues
2. **Review SKILL.md** for agent behavior details
3. **Test parser.py manually** to isolate issues
4. **Consult Docling docs**: [docling-project.github.io](https://docling-project.github.io/docling/)

### Feedback & Improvements

Contributions welcome! Key areas for enhancement:
- Multi-paper comparative analysis
- Vision integration (diagram understanding)
- Domain-specific templates (NLP, CV, RL, etc.)
- Interactive refinement workflows

---

## Version History

### v1.0 (2025-01-25)
- Initial release
- Core features: PDF/DOCX parsing, Research.md generation
- Docling integration with formula + table enrichment
- Comprehensive template with 12 sections
- No-code constraint enforcement

---

## Quick Start Example

```bash
# 1. Install the skill
cp -r research-architect ~/.claude/skills/
cd ~/.claude/skills/research-architect/scripts
pip install -r requirements.txt

# 2. Test the parser
python parser.py --version

# 3. Put a paper in your project
# (e.g., download deepseek_v3.pdf)

# 4. Start Claude Code
cd /path/to/your/project
claude

# 5. In Claude Code, type:
# "Analyze deepseek_v3.pdf and create an implementation plan"

# 6. Review the generated Research.md
cat Research.md
```

---

**Ready to transform papers into precision plans.** 🎯
