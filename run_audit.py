#!/usr/bin/env python3
"""
Ghost_Audit CLI with Gemini Code Fixer - Enhanced security auditing with automatic fix generation

Usage:
    python run_audit_with_fixes.py <repo_url>

Examples:
    python run_audit_with_fixes.py https://github.com/user/repo
    
The tool will:
1. Auto-detect running localhost servers
2. Run security audit
3. Use Gemini CLI to generate code fixes for all vulnerabilities
"""

import sys
import os
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent / "backend"))

from backend.app.agentic.graph.audit_graph import audit_app
from backend.app.core.logging import setup_logging, logger
from backend.app.services.github import GitHubService
from backend.app.services.localhost_detector import prompt_user_for_localhost


def print_banner():
    """Print Ghost_Audit banner"""
    print("\n" + "="*80)
    print("👻 GHOST_AUDIT - Autonomous Security Auditing with AI Code Fixes")
    print("="*80)


def print_usage():
    """Print usage instructions"""
    print("\nUsage: python run_audit_with_fixes.py <repo_url>")
    print("\nExamples:")
    print("  python run_audit_with_fixes.py https://github.com/user/repo")
    print()
    print("Features:")
    print("  ✓ Auto-detects running localhost servers")
    print("  ✓ Performs comprehensive security audit")
    print("  ✓ Uses Gemini CLI to generate code fixes")
    print("  ✓ Provides complete fixed code for each vulnerability")
    print()
    print("Required:")
    print("  - GOOGLE_API_KEY environment variable")
    print("  - Gemini CLI installed (npm install -g @google/generative-ai-cli)")
    print()


def check_environment():
    """Check if required environment variables and tools are set"""
    # Check API key
    if not os.getenv("GOOGLE_API_KEY"):
        print("\n❌ ERROR: GOOGLE_API_KEY environment variable not set!")
        print("\nPlease set it in your .env file or environment:")
        print("  export GOOGLE_API_KEY='your-key-here'")
        print("\nGet your API key at: https://aistudio.google.com/app/apikey")
        return False
    
    # Check Gemini CLI
    import subprocess
    try:
        result = subprocess.run(
            ["gemini", "--version"],
            capture_output=True,
            timeout=5
        )
        if result.returncode != 0:
            print("\n⚠️  WARNING: Gemini CLI not found or not working")
            print("\nInstall it with:")
            print("  npm install -g @google/generative-ai-cli")
            print("\nCode fixes will be skipped without Gemini CLI.")
            return "partial"
    except (FileNotFoundError, subprocess.TimeoutExpired):
        print("\n⚠️  WARNING: Gemini CLI not found")
        print("\nInstall it with:")
        print("  npm install -g @google/generative-ai-cli")
        print("\nCode fixes will be skipped without Gemini CLI.")
        return "partial"
    
    return True


def display_summary(summary):
    """Display generated security summary"""
    if not summary:
        print("\n✅ No summary generated")
        return
    
    print("\n" + "="*80)
    print("📊 GEMINI SECURITY SUMMARY")
    print("="*80)
    print()
    print(summary)
    print()
    print("="*80)


def save_summary_report(summary, output_dir):
    """Save security summary to a report file"""
    if not summary:
        return None
    
    from datetime import datetime
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Save as text file
    summary_file = output_dir / f"security_summary_{timestamp}.txt"
    
    with open(summary_file, 'w', encoding='utf-8') as f:
        f.write("="*80 + "\n")
        f.write("GHOST_AUDIT - SECURITY SUMMARY\n")
        f.write("="*80 + "\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("="*80 + "\n\n")
        f.write(summary)
        f.write("\n\n" + "="*80 + "\n")
    
    return summary_file


def main():
    """Main CLI function"""
    
    print_banner()
    
    # Check arguments
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)
    
    # Check environment
    env_status = check_environment()
    if env_status == False:
        sys.exit(1)
    
    # Setup logging
    setup_logging()
    
    # Get repo URL
    repo_url = sys.argv[1]
    
    if not repo_url.startswith("http"):
        print(f"\n❌ ERROR: Please provide a GitHub repository URL")
        print(f"   Got: {repo_url}")
        print_usage()
        sys.exit(1)
    
    print(f"\n📦 Target Repository: {repo_url}")
    
    # Auto-detect localhost
    print(f"\n🔍 Detecting running localhost servers...")
    api_url = prompt_user_for_localhost()
    
    if api_url:
        print(f"\n✓ Using API URL: {api_url}")
        print(f"   Mode: Static + Dynamic Analysis")
    else:
        print(f"\n✓ No API URL selected")
        print(f"   Mode: Static Analysis Only")
    
    print(f"\n⏳ Starting comprehensive audit...")
    print(f"   This may take 2-3 minutes...")
    print()
    
    github_service = None
    
    try:
        # Clone repository
        print(f"\n📥 Cloning repository...")
        github_service = GitHubService(
            repo_url=repo_url,
            commit_hash=None
        )
        repo_path = github_service.clone()
        print(f"   ✓ Cloned to: {repo_path}")
        
        # Run audit with code fixer
        print(f"\n🤖 Running multi-agent security audit...")
        result = audit_app.invoke({
            "repo_url": repo_url,
            "repo_path": repo_path,
            "commit_hash": None,
            "api_base_url": api_url
        })
        
        # Display audit results
        print("\n" + "="*80)
        print("📊 AUDIT RESULTS")
        print("="*80)
        
        report = result["final_report"]
        summary = report["summary"]
        
        print(f"\n📈 Summary:")
        print(f"   Total Vulnerabilities: {summary['total_vulnerabilities']}")
        print(f"   Static (SAST): {summary['static_vulnerabilities']}")
        print(f"   Dynamic (Attacks): {summary['dynamic_vulnerabilities']}")
        
        if summary.get('by_severity'):
            print(f"\n   By Severity:")
            for severity in ['HIGH', 'MEDIUM', 'LOW']:
                count = summary['by_severity'].get(severity, 0)
                if count > 0:
                    emoji = "🔴" if severity == "HIGH" else "🟡" if severity == "MEDIUM" else "🟢"
                    print(f"      {emoji} {severity}: {count}")
        
        # Display Gemini security summary
        security_summary = result.get("vulnerability_summary", "")
        if security_summary:
            display_summary(security_summary)
        
        # Save reports
        output_dir = Path("./reports")
        output_dir.mkdir(exist_ok=True)
        
        import json
        from datetime import datetime
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save audit report (JSON format with all vulnerabilities)
        report_file = output_dir / f"audit_report_{timestamp}.json"
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2)
        
        print(f"\n📄 Audit report saved to: {report_file}")
        
        # Save security summary
        if security_summary:
            summary_file = save_summary_report(security_summary, output_dir)
            if summary_file:
                print(f"📊 Security summary saved to: {summary_file}")
        
        # Final message
        print("\n" + "="*80)
        if summary['total_vulnerabilities'] == 0:
            print("✅ No vulnerabilities found! Your code looks secure.")
        else:
            print(f"✅ Audit complete!")
            print(f"   Found {summary['total_vulnerabilities']} vulnerabilities")
            if security_summary:
                print(f"   Generated security summary with Gemini API")
            print(f"\n   Review the reports above for details.")
        print("="*80)
        print()
        
        # Cleanup
        if github_service:
            github_service.cleanup()
            print(f"🧹 Cleaned up temporary files\n")
        
        return 0 if summary['total_vulnerabilities'] == 0 else 1
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Audit interrupted by user")
        if github_service:
            github_service.cleanup()
        return 130
        
    except Exception as e:
        print(f"\n❌ ERROR: Audit failed!")
        print(f"   {str(e)}")
        logger.exception("Audit failed")
        print(f"\n📋 Check logs for details: logs/agent.log")
        
        if github_service:
            github_service.cleanup()
        
        return 1


if __name__ == "__main__":
    sys.exit(main())
