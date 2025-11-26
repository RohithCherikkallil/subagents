# Research Architect: Technical Architecture

Comprehensive technical documentation of the Research Architect skill implementation.

---

## System Overview

The Research Architect is a Claude Code skill implementing the "Paper-to-Code" pipeline described in the design document. It functions as a specialized sub-agent that transforms research papers into structured implementation plans without generating executable code.

### Core Principle

**Separation of Concerns**: Architectural planning (Research Architect) is strictly decoupled from code implementation (coding agents).

This separation:
- Reduces hallucination risks
- Enables verification before implementation
- Creates reusable architectural artifacts
- Improves reproducibility

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         USER INPUT                          │
│  "Analyze DeepSeek-V3 paper and create implementation plan" │
└──────────────────┬──────────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────────┐
│                  CLAUDE CODE CLI (Orchestrator)             │
│  - Intent Recognition: Detects "paper analysis" request     │
│  - Skill Routing: Activates research-architect skill        │
│  - Context Management: Loads SKILL.md persona                │
└──────────────────┬──────────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────────┐
│              RESEARCH ARCHITECT AGENT (SKILL.md)            │
│                                                             │
│  Workflow States:                                           │
│  ┌────────────────────────────────────────────────┐        │
│  │ 1. INGEST: Document Discovery                  │        │
│  │    - Use filesystem tools to locate paper      │        │
│  │    - Validate file path and format             │        │
│  └─────────────┬──────────────────────────────────┘        │
│                │                                             │
│                ▼                                             │
│  ┌────────────────────────────────────────────────┐        │
│  │ 2. PARSE: Execute parser.py                    │────┐   │
│  │    - Shell out to Python script                │    │   │
│  │    - Capture Markdown output                   │    │   │
│  └─────────────┬──────────────────────────────────┘    │   │
│                │                                         │   │
│                ▼                                         ▼   │
│  ┌──────────────────────────────┐   ┌──────────────────────┐
│  │ 3. ANALYZE: Extract Details  │   │   PARSER.PY (Docling)│
│  │    - Mathematical equations   │   │                      │
│  │    - Model architecture       │   │  Pipeline Options:   │
│  │    - Hyperparameters          │◄──│  • formula_enrich    │
│  │    - Training configs         │   │  • table_structure   │
│  └─────────────┬─────────────────┘   │  • code_enrich       │
│                │                      │                      │
│                ▼                      │  Input: PDF/DOCX     │
│  ┌────────────────────────────────┐  │  Output: Markdown    │
│  │ 4. SYNTHESIZE: Create Plan     │  └──────────────────────┘
│  │    - Load Research_Template.md │         │
│  │    - Populate all 12 sections  │◄────────┘
│  │    - Dependency linearization  │
│  │    - Flag ambiguities          │
│  └─────────────┬─────────────────┘
│                │
│                ▼
│  ┌────────────────────────────────┐
│  │ 5. VALIDATE: Quality Check     │
│  │    - Reflexive review          │
│  │    - Coverage verification     │
│  │    - Confidence assessment     │
│  └─────────────┬─────────────────┘
│                │
└────────────────┼─────────────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────────────────────┐
│                    ARTIFACT DELIVERY                         │
│                                                              │
│  Research.md (Structured Markdown Document)                 │
│  ├── Mathematical Foundations (LaTeX equations)             │
│  ├── Architecture Specification (layer-by-layer)            │
│  ├── Data Pipeline (preprocessing, augmentation)            │
│  ├── Training Configuration (hyperparameters, optimizer)    │
│  ├── Implementation Plan (6 phases, dependency-ordered)     │
│  └── Ambiguities & Risks (transparency)                     │
│                                                              │
│  Usage: Feed to coding agent or manual implementation       │
└─────────────────────────────────────────────────────────────┘
```

---

## Component Specifications

### 1. SKILL.md (Agent Definition)

**Purpose**: Defines the agent's persona, capabilities, and workflow.

**Key Sections**:

#### Frontmatter (YAML)
```yaml
name: research-architect
description: >
  Reads research papers (PDF, DOCX, TXT) and creates detailed,
  step-by-step implementation plans (Research.md)
tools:
  - bash
  - python
```

**Function**:
- `name`: Unique identifier for skill routing
- `description`: Used by Claude's semantic intent matcher
- `tools`: Declares required system permissions

#### System Prompt (Markdown)

**Role Definition**:
```
You are a Principal Research Engineer specializing in Reproducibility.
Your mission: Deconstruct academic papers into rigorous, implementable specifications.
```

**Critical Constraints**:
1. **No-Code Constraint**: `FORBIDDEN from generating executable code`
2. **Mathematical Precision**: All equations in LaTeX with variable definitions
3. **Detail Oriented**: Specify exact hyperparameters, not generic descriptions
4. **Dependency Linearization**: Present in implementation order, not paper order

#### Workflow Definition

5-step rigid process:
1. **Document Discovery**: Locate target file
2. **Deep Parsing**: Execute parser.py with Docling
3. **Systematic Analysis**: Extract equations, architectures, hyperparameters
4. **Plan Synthesis**: Populate Research_Template.md
5. **Quality Check**: Reflexive review before delivery

**Error Handling**:
- Missing files → Ask user for correct path
- Parser failures → Guide user to install dependencies
- Ambiguous papers → Flag uncertainties in Research.md

---

### 2. parser.py (Document Intelligence)

**Purpose**: Convert research papers (binary formats) into semantic Markdown.

**Technology**: IBM Docling library (document intelligence framework)

**Architecture**:

```python
Main Flow:
├── Argument Parsing (argparse)
│   ├── document_path (required)
│   ├── --verbose (optional)
│   └── --version (optional)
│
├── Validation
│   ├── File existence check
│   ├── Format validation (.pdf, .docx, .txt)
│   └── Readable permissions
│
├── Docling Configuration
│   ├── PdfPipelineOptions
│   │   ├── do_formula_enrichment = True
│   │   ├── do_table_structure = True
│   │   ├── do_code_enrichment = True
│   │   └── generate_picture_images = False
│   │
│   └── DocumentConverter initialization
│
├── Conversion
│   ├── converter.convert(document_path)
│   ├── Format auto-detection (PDF/DOCX/TXT)
│   └── Enrichment pipeline execution
│
├── Export
│   ├── result.document.export_to_markdown()
│   └── LaTeX embedding for equations
│
└── Output
    ├── Print to stdout (Claude captures)
    └── Error messages to stderr
```

**Key Features**:

1. **Formula Enrichment** (`do_formula_enrichment = True`)
   - Uses specialized OCR models
   - Converts visual equations → LaTeX strings
   - Preserves mathematical notation fidelity

2. **Table Structure Recovery** (`do_table_structure = True`)
   - Computer vision for row/column detection
   - Outputs Markdown tables (pipes and hyphens)
   - Preserves hyperparameter table structure

3. **Code Enrichment** (`do_code_enrichment = True`)
   - Identifies code snippets in papers
   - Wraps in Markdown code fences
   - Prevents confusion with implementation instructions

**Input/Output Contract**:
```
Input:  /path/to/paper.pdf
Output: Markdown string (stdout)
        ├── Section headers (# ## ###)
        ├── LaTeX equations ($$...$$)
        ├── Markdown tables (|---|---|)
        ├── Code blocks (```lang...```)
        └── Clean text (headers/footers stripped)
```

**Error Handling**:
- File not found → Exit code 1, stderr message
- Unsupported format → Exit code 1, helpful error
- Empty output → Exit code 1, suggests OCR or re-download
- Docling import error → Exit code 1, installation guide

---

### 3. Research_Template.md (Output Scaffold)

**Purpose**: Ensures consistent, complete output structure.

**Philosophy**: "Template Prompting Pattern" — force agent to fill in specific sections, reducing omissions.

**Structure** (12 sections):

1. **Executive Summary**
   - Research objective (what problem?)
   - Core innovation (what's new?)
   - Implementation scope
   - Complexity assessment
   - Key dependencies

2. **Mathematical & Theoretical Foundations**
   - All core equations (LaTeX)
   - Variable definitions
   - Algorithm logic (pseudocode)
   - Theoretical guarantees

3. **Model Architecture Specification**
   - High-level architecture table
   - Detailed component specifications
   - Input/output dimensions
   - Activation functions, initialization

4. **Data Pipeline Strategy**
   - Dataset specification
   - Preprocessing pipeline (ordered steps)
   - Augmentation strategies
   - DataLoader configuration

5. **Training Configuration**
   - Optimizer settings (type, hyperparameters)
   - Learning rate schedule
   - Loss function configuration
   - Training procedure

6. **Step-by-Step Implementation Guide**
   - **Phase 1**: Environment Setup
   - **Phase 2**: Data Pipeline
   - **Phase 3**: Model Architecture
   - **Phase 4**: Loss & Metrics
   - **Phase 5**: Training Loop
   - **Phase 6**: Evaluation & Analysis

7. **Hyperparameter Summary Table**
   - Consolidated reference
   - Source citations (e.g., "Section 3.2")

8. **Ambiguities & Assumptions**
   - Missing information
   - Ambiguous statements
   - Inferred values (marked explicitly)

9. **Implementation Risks & Mitigation**
   - Technical risks (GPU memory, etc.)
   - Reproducibility risks

10. **Next Steps & Recommendations**
    - Immediate actions
    - Long-term considerations
    - Open questions for authors

11. **References & Resources**
    - Paper citation
    - Supplementary materials
    - Related papers

12. **Appendix**
    - Mathematical derivations (if needed)

**Design Rationale**:
- **Dependency-Aware**: Phase 2 before Phase 3 (data before model)
- **Verification-Ready**: Clear sections for human review
- **Implementation-Ready**: Direct mapping to coding tasks
- **Transparency**: Explicit ambiguity section prevents silent assumptions

---

### 4. requirements.txt (Dependency Specification)

**Core Dependency**:
```
docling>=2.0.0
```

**Why Docling?**
- **Unified Data Model**: Handles PDF, DOCX, HTML with single API
- **Advanced Layout Analysis**: Computer vision for reading order
- **Enrichment Features**: Formula, table, code extraction
- **Metadata Extraction**: Authors, titles, references
- **Active Development**: IBM Research backing

**Alternatives Considered**:
- **Marker**: Faster but less robust for complex tables
- **PyPDF2/PDFMiner**: No semantic understanding
- **Tesseract OCR**: No layout awareness

**Optional Dependencies** (commented):
- `torch` + `torchvision`: GPU acceleration for OCR
- `pypdf`: Fallback for simple extraction
- `pdfplumber`: Alternative table extraction

---

## Data Flow Analysis

### Typical Execution Trace

```
1. User Input
   └─> "Analyze DeepSeek-V3.pdf and create implementation plan"

2. Claude Code Intent Recognition
   └─> Matches: ["analyze", "paper", "implementation", "plan"]
   └─> Activates: research-architect skill

3. SKILL.md Loading
   └─> System prompt: "You are a Principal Research Engineer..."
   └─> Workflow: 5-step process loaded into agent context

4. Step 1: Document Discovery
   └─> Execute: ls command
   └─> Find: DeepSeek-V3.pdf (or user provides path)
   └─> Validate: File exists, format supported

5. Step 2: Deep Parsing
   └─> Execute: python scripts/parser.py DeepSeek-V3.pdf
   └─> Docling runs:
       ├─ Load PDF (binary)
       ├─ Layout analysis (computer vision)
       ├─ Formula extraction (OCR → LaTeX)
       ├─ Table structure recovery
       └─ Export to Markdown

   └─> Output captured by Claude (stdout):
       """
       # DeepSeek-V3: Mixture-of-Experts Language Model

       ## Abstract
       We introduce DeepSeek-V3, a powerful Mixture-of-Experts...

       ## 2. Multi-Head Latent Attention
       The MLA mechanism is defined as:
       $$\text{MLA}(X) = \text{Concat}(h_1, ..., h_H)W^O$$
       where...

       | Parameter | Value |
       |-----------|-------|
       | Hidden dim | 2048 |
       | Num heads | 32 |
       """

6. Step 3: Systematic Analysis
   └─> Parse Markdown in context
   └─> Extract:
       ├─ Equations: MLA formula, Load Balancing Loss
       ├─ Architecture: MoE router, expert layers
       ├─ Hyperparameters: Hidden dim=2048, heads=32
       ├─ Training: AdamW, LR schedule, FP8 training
       └─ Data: Training corpus, tokenization

7. Step 4: Plan Synthesis
   └─> Load: templates/Research_Template.md
   └─> Populate sections:
       ├─ Section 1: Executive Summary
       │   └─ "Core Innovation: Multi-Head Latent Attention reduces..."
       │
       ├─ Section 2: Mathematical Foundations
       │   └─ $$\text{MLA}(X) = ...$$ with variable definitions
       │
       ├─ Section 3: Model Architecture
       │   └─ Layer-by-layer table: Embedding → MLA → MoE → Output
       │
       ├─ Section 5: Training Configuration
       │   └─ Optimizer: AdamW, LR=1e-4, FP8 precision
       │
       └─ Section 6: Implementation Plan
           ├─ Phase 1: Setup (Install PyTorch, download tokenizer)
           ├─ Phase 2: Data (Implement custom tokenizer)
           ├─ Phase 3: MLA Block (Implement latent attention)
           ├─ Phase 4: MoE Layer (Implement router + experts)
           ├─ Phase 5: Training Loop (FP8 support, gradient accumulation)
           └─ Phase 6: Evaluation (Benchmark on downstream tasks)

8. Step 5: Quality Check
   └─> Review: Does plan cover all equations from paper?
   └─> Check: Are hyperparameters from Table 3 included?
   └─> Verify: Is implementation order correct (tokenizer before model)?
   └─> Confidence: 85% (some details on FP8 training are ambiguous)

9. Artifact Delivery
   └─> Write: Research.md to current directory
   └─> Report to user:
       """
       ✅ Research analysis complete. I have generated Research.md
       with a 6-phase implementation plan. The architecture relies
       on Multi-Head Latent Attention and DeepSeekMoE.

       Key findings:
       - Hidden dimension: 2048
       - Number of experts: 64 (8 active per token)
       - Training: FP8 mixed precision

       You can now ask me to start coding Phase 1, or review the
       plan first.
       """

10. User Verification
    └─> User opens Research.md
    └─> Reviews mathematical foundations
    └─> Checks implementation plan phases
    └─> Verifies no Python code (only specifications)
    └─> Confirms ambiguities are flagged

11. Implementation Handoff
    └─> User: "Implement Phase 1 from Research.md"
    └─> Coding agent reads Research.md as specification
    └─> Implements without needing to re-read PDF
```

---

## Design Patterns Applied

### 1. Separation of Concerns

**Planning vs. Implementation**:
- Research Architect → What to build (specification)
- Coding Agent → How to build (implementation)

**Benefits**:
- No hallucinated code in planning phase
- Verifiable intermediate artifact
- Coding agent has clear requirements

### 2. Template Prompting

**Pattern**: Force agent to fill structured template.

**Implementation**: Research_Template.md with 12 required sections.

**Benefits**:
- Reduces omissions (agent can't skip sections)
- Ensures consistency across different papers
- Enables systematic review

### 3. Dependency Injection

**Pattern**: Agent receives tools via configuration, not hardcoded.

**Implementation**: SKILL.md declares required tools (`bash`, `python`).

**Benefits**:
- Permission model enforced by Claude Code
- Tools can be swapped (e.g., different parser)
- Security through explicit declarations

### 4. Pipeline Architecture

**Pattern**: Multi-stage processing with clear interfaces.

**Stages**:
1. Ingest (file → bytes)
2. Parse (bytes → structured Markdown)
3. Analyze (Markdown → extracted entities)
4. Synthesize (entities → Research.md)
5. Validate (Research.md → quality check)

**Benefits**:
- Each stage testable independently
- Failures isolated to specific stages
- Easy to optimize individual components

### 5. Fail-Fast with Helpful Errors

**Pattern**: Validate early, provide actionable error messages.

**Implementation**:
- parser.py validates file existence immediately
- Unsupported formats → suggest alternatives
- Empty output → suggest OCR or re-download

**Benefits**:
- User doesn't waste time on doomed operations
- Clear guidance for remediation

### 6. Reflexion (Self-Critique)

**Pattern**: Agent reviews its own output before delivery.

**Implementation**: Step 5 in workflow (Quality Check).

**Benefits**:
- Catches missing details (e.g., hyperparameters in appendices)
- Verifies coverage against parsed text
- Improves output quality without human intervention

---

## Token Optimization Strategies

### Problem
Research papers can be 15,000+ tokens, but implementation plans should be <5,000 tokens.

### Solutions

1. **Selective Section Reading**
   - Focus: Method, Experiments, Appendices
   - Skip: Related Work, Extensive literature reviews
   - Saves: ~40% tokens

2. **Formula Compression**
   - LaTeX is more compact than textual descriptions
   - "$L = \alpha L_1 + \beta L_2$" vs. "Loss is weighted sum..."
   - Saves: ~30% tokens for math-heavy papers

3. **Table Preservation**
   - Markdown tables more compact than prose
   - Preserves exact values without ambiguity
   - Saves: ~50% tokens vs. describing tables in text

4. **Streaming Output**
   - parser.py prints to stdout (not returned as JSON)
   - Claude captures incrementally
   - Reduces memory overhead

---

## Security Considerations

### Permissions Model

**Declared Capabilities** (SKILL.md):
```yaml
tools:
  - bash  # For executing parser.py
  - python  # For running Python script
```

**Restricted Operations**:
- No network access (parser works offline)
- No file writes outside working directory
- No execution of arbitrary user code

### Input Validation

**parser.py checks**:
1. File exists
2. File is readable
3. Format is supported (.pdf, .docx, .txt)
4. Not a directory (type check)

**Prevents**:
- Path traversal attacks
- Arbitrary code execution
- Resource exhaustion (file size limits implicit in Docling)

### Output Sanitization

**No code generation**:
- SKILL.md explicitly forbids Python/C++ code blocks
- Prevents injection of malicious code into Research.md
- Coding agent receives only specifications, not executable code

---

## Testing Strategy

### Unit Tests (parser.py)

```python
def test_parser_valid_pdf():
    """Test parsing a valid text-based PDF"""
    result = parse_document("test_papers/simple.pdf")
    assert "Abstract" in result
    assert "$$" in result  # LaTeX equations present

def test_parser_invalid_format():
    """Test rejection of unsupported formats"""
    with pytest.raises(ValueError):
        parse_document("test.exe")

def test_parser_missing_file():
    """Test handling of non-existent files"""
    with pytest.raises(FileNotFoundError):
        parse_document("nonexistent.pdf")
```

### Integration Tests (Full Workflow)

```bash
# Test 1: Simple paper
claude "Analyze test_papers/simple.pdf and create plan"
# Verify: Research.md exists, has all sections

# Test 2: Complex paper with tables
claude "Analyze test_papers/transformer.pdf and create plan"
# Verify: Hyperparameter table extracted, equations in LaTeX

# Test 3: Scanned PDF
claude "Analyze test_papers/scanned.pdf and create plan"
# Verify: OCR warning issued, output quality acceptable
```

### Validation Tests (Output Quality)

```python
def validate_research_md(filepath):
    """Validate Research.md structure and content"""
    content = open(filepath).read()

    # Check all required sections present
    required_sections = [
        "Executive Summary",
        "Mathematical & Theoretical Foundations",
        "Model Architecture Specification",
        # ... all 12 sections
    ]
    for section in required_sections:
        assert section in content, f"Missing section: {section}"

    # Check no Python code blocks
    assert "```python" not in content, "Contains Python code (forbidden)"

    # Check LaTeX equations present
    assert "$$" in content or "$" in content, "No LaTeX equations found"

    # Check hyperparameter table present
    assert "|" in content, "No Markdown tables found"
```

---

## Performance Characteristics

### Latency

| Operation | Time | Notes |
|-----------|------|-------|
| Skill activation | <1s | Intent recognition + loading |
| File discovery | <1s | Filesystem scan |
| PDF parsing (10 pages) | 5-15s | Docling processing |
| PDF parsing (50 pages) | 30-60s | Scales ~linear |
| Analysis & synthesis | 10-30s | Claude reasoning |
| Total (typical) | 30-60s | For standard 20-page paper |

### Token Usage

| Component | Tokens | Notes |
|-----------|--------|-------|
| SKILL.md system prompt | ~3,500 | Loaded once per session |
| Parsed paper (20 pages) | ~8,000 | Input to analysis |
| Research.md template | ~4,000 | Structure reference |
| Generated Research.md | ~3,000 | Compressed specification |
| Total context | ~18,500 | Well within limits |

### Compression Ratio

- **Input**: 15,000 tokens (full paper)
- **Output**: 3,000 tokens (Research.md)
- **Compression**: 5:1 ratio
- **Information Loss**: Intentional (removes prose, keeps specs)

---

## Extensibility Points

### 1. Custom Templates

**Location**: `templates/Research_Template.md`

**Modifications**:
- Add domain-specific sections (e.g., "RL Environment Setup")
- Reorder sections for different workflows
- Include additional analysis dimensions

**Example**: NLP-specific template
```markdown
## 7. Tokenization & Vocabulary

### 7.1 Tokenizer Specification
- Type: [BPE, WordPiece, SentencePiece]
- Vocabulary size: [number]
- Special tokens: [CLS], [SEP], [PAD], etc.
```

### 2. Parser Extensions

**Location**: `scripts/parser.py`

**Modifications**:
- Enable/disable specific Docling features
- Add preprocessing hooks
- Integrate alternative parsing libraries

**Example**: Enable OCR for scanned documents
```python
pipeline_options.do_ocr = True
pipeline_options.ocr_engine = "tesseract"
```

### 3. Agent Behavior Customization

**Location**: `SKILL.md` system prompt

**Modifications**:
- Adjust analysis depth
- Add domain expertise (e.g., "You specialize in NLP papers")
- Modify output verbosity

**Example**: Add NLP expertise
```markdown
## Domain Expertise

You have specialized knowledge in Natural Language Processing.
When analyzing NLP papers, pay special attention to:
- Tokenization schemes and vocabulary construction
- Attention mechanisms and their variants
- Evaluation metrics (BLEU, ROUGE, BERTScore)
```

### 4. Multi-Language Support

**Current**: English-focused

**Extension**: Modify SKILL.md to handle multilingual papers
```markdown
## Language Handling

If the paper is not in English:
1. Preserve original language for key terms
2. Provide English translations in parentheses
3. Note any language-specific considerations
```

---

## Maintenance & Evolution

### Version Control

**Current**: v1.0 (Initial release)

**Versioning Strategy**:
- **Major**: Breaking changes to output format or workflow
- **Minor**: New features (e.g., multi-paper support)
- **Patch**: Bug fixes, documentation updates

### Dependency Updates

**Docling**: Monitor for updates
```bash
pip install --upgrade docling
```

**Breaking Changes**: Test parser.py after Docling updates

### Skill Updates

**Process**:
1. Modify SKILL.md or parser.py
2. Test with representative papers
3. Update version in README.md
4. Document changes in CHANGELOG.md

---

## Conclusion

The Research Architect skill implements a production-ready "Paper-to-Code" pipeline that:

✅ **Preserves Fidelity**: Mathematical and tabular content extracted accurately
✅ **Prevents Hallucination**: No-code constraint ensures specifications, not assumptions
✅ **Enables Verification**: Research.md is human-reviewable before implementation
✅ **Improves Reproducibility**: Complete hyperparameter and architecture capture
✅ **Scales Efficiently**: Token compression, selective parsing for large documents

**Design Philosophy**: Rigorous planning before coding, transparency over assumptions, specifications over examples.

**Next Evolution**: Multi-paper synthesis, vision integration (diagram understanding), interactive refinement.
