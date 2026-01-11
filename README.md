# 👻 Ghost_Audit

> **Autonomous Multi-Agent AI Security Auditing System**

An intelligent, graph-based security auditing platform that performs deep, contextual security analysis of GitHub repositories and APIs using coordinated AI agents with strict safety controls.

---

## 🎯 Overview

Ghost_Audit is an advanced security auditing system that leverages Large Language Models (LLMs) within a supervised, multi-agent architecture to detect complex security vulnerabilities that traditional tools miss. Unlike conventional security scanners that only catch surface-level issues, Ghost_Audit reasons about business logic, identifies multi-step attack chains, and discovers cross-component vulnerabilities through intelligent analysis.

---

## ❌ The Problem

Modern software systems face critical security challenges that traditional tools cannot address:

### **Limitations of Traditional Security Tools**

Traditional security tools (static analyzers, linters, vulnerability scanners) are effective at detecting:
- ✅ Syntax errors
- ✅ Outdated dependencies  
- ✅ Known CVEs
- ✅ Common code patterns

However, they **fail to identify higher-order security risks** such as:
- ❌ Business-logic flaws
- ❌ Multi-step attack chains
- ❌ Cross-component vulnerabilities
- ❌ Authorization bypass patterns
- ❌ API misuse scenarios

### **Why Manual Audits Fall Short**

Advanced vulnerabilities emerge from **interactions between multiple modules, APIs, and workflows** rather than isolated code defects. Detecting them requires:
- Human security expertise
- Manual audits across entire codebases
- Significant time investment
- Deep understanding of business context

This makes **continuous and scalable security auditing impractical** for fast-moving development teams.

### **The LLM Challenge**

While Large Language Models show promise in reasoning about code and system behavior, **naïve LLM usage introduces critical risks**:
- 🔴 Non-deterministic outputs
- 🔴 Hallucinated vulnerabilities  
- 🔴 Unsafe autonomous execution
- 🔴 Lack of structured decision-making
- 🔴 Insufficient verification mechanisms

**The Gap:** There is no reliable, autonomous, and scalable system that can perform deep contextual security audits while maintaining safety and accuracy.

---

## ✨ The Solution

Ghost_Audit addresses these challenges through an **Autonomous Multi-Agent AI Security System** that:

### **Core Capabilities**

1. **Deep Contextual Auditing**  
   Performs comprehensive security analysis across entire repositories and APIs, understanding code context, business logic, and inter-component relationships.

2. **Business Logic Reasoning**  
   Identifies security flaws that emerge from business logic rather than code-level defects, including authorization bypasses, privilege escalation paths, and workflow exploitation.

3. **Attack Chain Discovery**  
   Reasons about multi-step attack scenarios, mapping how vulnerabilities can be chained together to achieve security objectives.

4. **Safe Autonomous Execution**  
   Combines LLM reasoning with deterministic execution, strict supervision, and safety constraints to ensure reliable and controlled auditing.

5. **Actionable Structured Output**  
   Produces verifiable, reproducible security findings with detailed evidence, severity ratings, and remediation guidance.

### **Design Principles**

- **🛡️ Safety First:** Strict constraints prevent unsafe execution and limit LLM autonomy
- **🔍 Planner-Only LLM:** LLMs plan attacks but never execute them
- **🎯 Deterministic Execution:** Attack modules use predefined, tested primitives
- **📊 Structured Outputs:** All findings are validated against strict schemas
- **🔄 Graph-Based Flow:** LangGraph orchestrates agent coordination with explicit state management
- **✅ Human-Verifiable:** All findings include evidence and can be independently verified

---

## 🏗️ Architecture

Ghost_Audit uses a **supervised multi-agent graph architecture** powered by LangGraph:

### **Agent Roles**

1. **Code Scanner Agent**  
   Analyzes repository structure, identifies endpoints, and extracts security-relevant code patterns.

2. **API Mapper Agent**  
   Builds comprehensive API maps, identifies sensitive operations, and detects missing security controls.

3. **Logic Reasoner Agent**  
   Reasons about business logic, generates attack hypotheses, and plans multi-step attack chains using LLM intelligence.

4. **Validator Agent**  
   Validates attack plans, filters hallucinations, and ensures safety constraints are met.

5. **Attack Executor Agent**  
   Executes validated attacks using deterministic, sandboxed modules (IDOR, Auth Bypass, Rate Abuse, Logic Replay).

6. **Reporter Agent**  
   Aggregates findings, generates structured reports, and provides actionable remediation guidance.

### **Safety Architecture**

- **Supervisor Node:** Orchestrates agent execution and enforces safety policies
- **State Machine:** Explicit state transitions with validation at each step
- **Attack Primitives:** Predefined, audited attack modules (no LLM-generated exploits)
- **Rate Limiting:** Built-in throttling to prevent abuse
- **Audit Logging:** Complete trace of all actions and decisions

---

## 🚀 Key Features

- ✅ **Autonomous Repository Analysis:** Clone and analyze any public GitHub repository
- ✅ **Multi-Agent Coordination:** Specialized agents work together through LangGraph orchestration
- ✅ **Business Logic Detection:** Identify flaws traditional scanners miss
- ✅ **Attack Chain Planning:** Multi-step vulnerability exploitation scenarios
- ✅ **Safe Execution:** Planner-only LLM with deterministic attack modules
- ✅ **Structured Reporting:** JSON-based findings with Markdown reports
- ✅ **Rate Limiting & Safety:** Built-in protections against abuse
- ✅ **Tracing & Observability:** LangSmith integration for full audit trails

---

## 🛠️ Technology Stack

- **Agent Framework:** LangGraph (LangChain)
- **Backend:** Python 3.13+ with FastAPI
- **Repository Analysis:** GitPython
- **HTTP Testing:** httpx with async support
- **Observability:** LangSmith tracing
- **Testing:** pytest with integration test support

---

## 📋 Prerequisites

- Python 3.13 or higher
- Git installed and configured
- Groq API key ([get one here](https://console.groq.com))
- LangSmith API key (optional, for tracing)
- GitHub token (for private repositories, optional)

---

## 🔧 Installation

```bash
# Clone the repository
git clone https://github.com/code-YK/Ghost_Audit
cd Ghost_Audit

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\Activate.ps1
# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys
```

---

## ⚙️ Configuration

Edit `.env` file with your settings:

```env
# LLM Configuration
GOOGLE_API_KEY=your_key
GEMINI_MOODEL=

# LangSmith Tracing (Optional)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key_here

# GitHub Access (Optional)
GITHUB_TOKEN=your_github_token_here

# Safety Limits
MAX_ATTACKS_PER_ENDPOINT=5
MAX_REQUESTS_PER_MINUTE=60
ATTACK_TIMEOUT_SECONDS=10
```

---

## 🎮 Usage

### **CLI Commands**

Ghost_Audit provides two modes of operation:

#### **1. Summary-Only Mode (Recommended)**
Generates human-readable security summary without code modifications:

```bash
python run_summary.py <repo_name>
```

#### **2. Gemini CLI Mode**
Use the Gemini CLI interface:

```bash
gemini
```

**Features:**
- ✅ Full security audit (static + dynamic)
- ✅ Human-readable security summary
- ✅ NO code fixes or modifications
- ✅ LLM used only as report generator
- ✅ Outputs JSON report + text summary

**Output:**
- `reports/audit_report_TIMESTAMP.json` - Complete vulnerability data
- `reports/security_summary_TIMESTAMP.txt` - Human-readable summary

### **Run Audit with Code Fixes**

```bash
python run_audit_with_fixes.py <repo_url>

# Example
python run_audit_with_fixes.py https://github.com/user/repo
```

**Features:**
- Full security audit (static + dynamic)
- Gemini API generates code fix suggestions
- Outputs JSON report + code fixes

### **Run Summary-Only Mode (Recommended)**

```bash
# Generate human-readable security summary only
python run_summary.py <repo_url>

# Example
python run_summary.py https://github.com/user/repo
```

**What it does:**
- ✅ Runs full security audit (static + dynamic)
- ✅ Generates human-readable security summary
- ✅ NO code fixes or file modifications
- ✅ LLM used only as report generator (no file access)
- ✅ Outputs JSON report + plain text summary

### **Programmatic Usage**

```python
from app.agentic.graph.audit_graph import audit_app, summary_app
from app.services.github import GitHubService

# Clone repository
github = GitHubService(repo_url="https://github.com/user/repo")
repo_path = github.clone()

# Option 1: Run audit with code fixes
result = audit_app.invoke({
    "repo_url": "https://github.com/user/repo",
    "repo_path": repo_path,
    "api_base_url": "http://localhost:8000",  # Optional
})

# Option 2: Run summary-only mode (no code fixes)
result = summary_app.invoke({
    "repo_url": "https://github.com/user/repo",
    "repo_path": repo_path,
    "api_base_url": "http://localhost:8000",  # Optional
})

# Access findings
print(result["final_report"])
print(result.get("security_summary", ""))  # Summary mode only
```

---

## 🔒 Security & Safety

### **Safety Guarantees**

1. **No LLM-Generated Exploits:** LLMs only plan; deterministic modules execute
2. **Rate Limiting:** Prevents abuse of target systems
3. **Timeout Protection:** All attacks have strict time limits
4. **Allowed Domains:** Configurable whitelist of permitted targets
5. **Audit Trail:** Complete logging of all actions

### **Ethical Usage**

⚠️ **WARNING:** Only use Ghost_Audit on:
- Your own applications
- Systems you have explicit permission to test
- Bug bounty programs that allow automated testing

Unauthorized security testing is illegal. Users are responsible for compliance with all applicable laws and regulations.

---

## 📊 Output

Ghost_Audit generates structured security reports including:

- **Executive Summary:** High-level findings and risk assessment
- **Vulnerability Details:** Each finding with evidence and severity
- **Attack Chains:** Multi-step exploitation scenarios
- **Remediation Guidance:** Specific fixes for identified issues
- **API Map:** Complete endpoint inventory
- **Risk Metrics:** Quantified security posture

Reports are saved in `./reports/` directory in both JSON and Markdown formats.

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Run integration tests only
pytest -m integration

# Run with verbose output
pytest -v -s

# Run specific test file
pytest backend/tests/test_audit_graph.py
```

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## ⚠️ Disclaimer

This tool is provided for educational and authorized security testing purposes only. The authors and contributors are not responsible for misuse or damage caused by this software. Always obtain proper authorization before testing any system you do not own.

---

## 🙏 Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph) and [LangChain](https://github.com/langchain-ai/langchain)
- Powered by Gemini LLM infrastructure
- Inspired by modern AI agent architectures and security research

---


---

## 🔒 Security & Safety

### **Safety Guarantees**

1. **No LLM-Generated Exploits:** LLMs only plan; deterministic modules execute
2. **Rate Limiting:** Prevents abuse of target systems
3. **Timeout Protection:** All attacks have strict time limits
4. **Allowed Domains:** Configurable whitelist of permitted targets
5. **Audit Trail:** Complete logging of all actions

### **Ethical Usage**

⚠️ **WARNING:** Only use Ghost_Audit on:
- Your own applications
- Systems you have explicit permission to test
- Bug bounty programs that allow automated testing

Unauthorized security testing is illegal. Users are responsible for compliance with all applicable laws and regulations.

---

## 📊 Output

Ghost_Audit generates structured security reports including:

- **Executive Summary:** High-level findings and risk assessment
- **Vulnerability Details:** Each finding with evidence and severity
- **Attack Chains:** Multi-step exploitation scenarios
- **Remediation Guidance:** Specific fixes for identified issues
- **API Map:** Complete endpoint inventory
- **Risk Metrics:** Quantified security posture

Reports are saved in `./reports/` directory in both JSON and Markdown formats.

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Run integration tests only
pytest -m integration

# Run with verbose output
pytest -v -s

# Run specific test file
pytest backend/tests/test_audit_graph.py
```

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## ⚠️ Disclaimer

This tool is provided for educational and authorized security testing purposes only. The authors and contributors are not responsible for misuse or damage caused by this software. Always obtain proper authorization before testing any system you do not own.

---

## 🙏 Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph) and [LangChain](https://github.com/langchain-ai/langchain)
- Powered by [Groq](https://groq.com/) LLM infrastructure
- Inspired by modern AI agent architectures and security research

---

**Made with 👻 by security researchers, for security researchers**
