from typing import Dict, Any, List
from collections import Counter
from app.core.logging import logger
from app.agentic.state.audit_state import SecurityAuditState
from app.agentic.agents.reporter.formatter import format_vulnerability


def reporter_agent(state: SecurityAuditState) -> Dict[str, Any]:
    """
    LangGraph node: Report & Explanation Agent.

    Reads:
    - confirmed_vulnerabilities
    - planned_attack_chains

    Writes:
    - final_report
    - severity_summary
    """

    logger.info("Reporter Agent started")

    confirmed = state.get("confirmed_vulnerabilities", [])
    attack_chains = state.get("planned_attack_chains", [])

    vulnerabilities: List[Dict[str, Any]] = []

    for vuln in confirmed:
        # Try to associate attack chain context
        chain_context = None
        for chain in attack_chains:
            if any(
                step["attack_type"] == vuln["attack_type"]
                for step in chain.get("steps", [])
            ):
                chain_context = [
                    step["attack_type"] for step in chain.get("steps", [])
                ]
                break

        vulnerabilities.append(
            format_vulnerability(vuln, chain_context)
        )

    severity_counts = Counter(
        vuln["severity"] for vuln in vulnerabilities
    )

    final_report = {
        "summary": {
            "total_vulnerabilities": len(vulnerabilities),
            "by_severity": dict(severity_counts),
        },
        "vulnerabilities": vulnerabilities,
    }

    logger.info(
        f"Report generated with {len(vulnerabilities)} vulnerabilities"
    )

    return {
        "final_report": final_report,
        "severity_summary": dict(severity_counts),
    }
