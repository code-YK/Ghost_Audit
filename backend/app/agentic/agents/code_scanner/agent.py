from typing import Dict, Any, List
from app.core.logging import logger
from app.agentic.state.audit_state import SecurityAuditState
from app.agentic.agents.code_scanner.extractors import (
    collect_source_files,
    scan_file_for_patterns,
)


def code_scanner_agent(state: SecurityAuditState) -> Dict[str, Any]:
    """
    LangGraph node: Code Scanner Agent.

    Reads:
    - repo_path (from GitHubService)

    Writes:
    - source_files
    - extracted_endpoints
    - detected_auth_mechanisms
    - missing_security_controls
    """

    logger.info("Code Scanner Agent started")

    repo_path = state.get("repo_path")
    if not repo_path:
        raise ValueError("repo_path missing from state")

    source_files = collect_source_files(repo_path)

    extracted_endpoints: List[Dict[str, Any]] = []
    detected_auth: List[str] = []
    missing_controls_agg: List[str] = []

    for file_path in source_files:
        result = scan_file_for_patterns(file_path)

        if result["has_endpoint"]:
            extracted_endpoints.append(
                {
                    "file": result["file"],
                }
            )

        if result["auth_detected"]:
            detected_auth.append(result["file"])

        missing_controls_agg.extend(result["missing_controls"])

    logger.info(
        f"Scanned {len(source_files)} files, "
        f"found {len(extracted_endpoints)} endpoint files"
    )

    return {
        "source_files": [str(p) for p in source_files],
        "extracted_endpoints": extracted_endpoints,
        "detected_auth_mechanisms": list(set(detected_auth)),
        "missing_security_controls": list(set(missing_controls_agg)),
    }
