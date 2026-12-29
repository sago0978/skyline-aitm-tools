#!/usr/bin/env python3
"""
aitm_checklist.py - Modification-specific AİTM/TSE dossier checklist generator.

Generates a standardized Markdown checklist for automotive modification
engineering projects, separating common registration documents,
modification-specific technical requirements, photo-based TSE review checks,
and post-approval steps.

Disclaimer: This script is a workflow aid only. Always verify current
requirements against the latest AİTM regulations and TSE APUT instructions.
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

COMMON_DOCUMENTS = [
    "Vehicle registration certificate (Ruhsat) — front and back legible scan",
    "Owner identity / company authorization document (anonymized in samples)",
    "Original or equivalent Certificate of Conformity (UYB / CoC) if required",
    "Modification invoice(s) and authorized workshop details",
    "Work order / assembly certificate where applicable",
    "Internal cross-check: VIN, engine code, weights, and dimensions match across all docs",
]

TSE_PHOTO_REVIEW_CHECKS = [
    "Clear exterior photos from all four sides (front, rear, left, right) showing plate/VIN area",
    "Legible VIN (chassis number) plate / stamped number photograph",
    "Clear photos of the modified area, mounting points, and serial/approval labels",
    "Internal technical responsibility check completed (TSE reviews uploaded photos; responsibility rests with the engineering firm)",
]

POST_APPROVAL_STEPS = [
    "Download and archive approved TSE project dossier",
    "Deliver required documents to the vehicle owner for TÜVTÜRK inspection",
    "Track notary registration update if the modification affects registration fields",
]

MODIFICATION_PROFILES: dict[str, dict[str, object]] = {
    "lpg_install": {
        "title": "LPG Conversion (Installation)",
        "items": [
            "LPG tank certificate, manufacturing date, and serial number verification",
            "Component type-approval (ECE R67 / R115) checks for tank, multivalve, and regulator",
            "Authorized installer assembly compliance report (Montaj Uygunluk Raporu)",
            "Gas-tightness / leak test confirmation",
            "Verify axle/total mass change does not exceed permitted limits",
        ],
    },
    "lpg_removal": {
        "title": "LPG Removal (Dismantling)",
        "items": [
            "Authorized workshop dismantling invoice and certificate",
            "Confirm removal of tank, multivalve, filler valve, piping, and ECU components",
            "Verify fuel system restoration to original configuration",
            "Updated curb weight check after LPG equipment removal",
            "Engine bay and trunk/underbody photos proving complete removal",
        ],
    },
    "towbar": {
        "title": "Towing Hook (Çeki Demiri) Installation",
        "items": [
            "Towbar EC/ECE type-approval certificate (ECE R55) matching vehicle model/variant",
            "Mounting kit invoice and authorized installation declaration",
            "Verify D-value, S-value (vertical load), and vehicle maximum towing/train mass (katar kütlesi)",
            "Electrical socket installation check (7-pin or 13-pin)",
            "Close-up photos of towbar type plate, mounting bolts, and rear clearance",
        ],
    },
    "caravan": {
        "title": "Caravan / Motor Caravan Conversion",
        "items": [
            "Base vehicle category check and target category classification (M1 special purpose)",
            "Interior layout drawing with dimensions (sleeping, seating, cooking, storage)",
            "Weight distribution and curb/gross vehicle mass calculation",
            "Seat and seatbelt anchorage documentation if seating changes",
            "Gas, electrical, and ventilation safety documentation where installed",
            "Detailed interior/exterior photographs confirming completed layout for TSE photo review",
        ],
    },
    "seat_removal": {
        "title": "Seat Removal / Seating Capacity Change",
        "items": [
            "Confirm original vs. target seating capacity and vehicle category impact",
            "Verify removal of seats and brackets (and closure of unused anchorage points if required)",
            "Updated curb weight / payload calculation",
            "Check partition/cargo barrier requirement if applicable to vehicle category",
            "Clear interior photographs showing updated seat layout",
        ],
    },
    "refrigerated_body": {
        "title": "Refrigerated Body (Frigo Kasa) Conversion",
        "items": [
            "Bodybuilder invoice, structural specifications, and material details",
            "External dimensions (length, width, height) and rear overhang verification",
            "Updated axle load distribution and maximum authorized mass calculation",
            "Cooling unit specifications and mounting safety check",
            "Side underrun / rear underrun protection and lighting compliance check",
        ],
    },
}


def render_checklist(mod_type: str, project_ref: str) -> str:
    """Build a Markdown checklist string for the selected modification type."""
    profile = MODIFICATION_PROFILES[mod_type]
    title = str(profile["title"])
    specific_items = list(profile["items"])  # type: ignore[arg-type]

    lines: list[str] = [
        f"# AİTM / TSE Project Checklist — {title}",
        "",
        f"- **Project Reference:** {project_ref}",
        f"- **Modification Code:** `{mod_type}`",
        f"- **Generated Date:** {date.today().isoformat()}",
        "",
        "> **Note:** Workflow aid only. Verify all technical thresholds and required documents against current AİTM regulations and TSE APUT instructions before submission.",
        "",
        "## 1. Common Documents",
        "",
    ]

    for item in COMMON_DOCUMENTS:
        lines.append(f"- [ ] {item}")

    lines.extend(["", f"## 2. Specific Checks — {title}", ""])
    for item in specific_items:
        lines.append(f"- [ ] {item}")

    lines.extend(["", "## 3. Photo & Technical Review (TSE Upload)", ""])
    for item in TSE_PHOTO_REVIEW_CHECKS:
        lines.append(f"- [ ] {item}")

    lines.extend(["", "## 4. Post-Approval Steps", ""])
    for item in POST_APPROVAL_STEPS:
        lines.append(f"- [ ] {item}")

    lines.append("")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a standardized AİTM/TSE Markdown checklist by modification type."
    )
    parser.add_argument(
        "mod_type",
        nargs="?",
        choices=sorted(MODIFICATION_PROFILES.keys()),
        help="Modification type code.",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all supported modification type codes and exit.",
    )
    parser.add_argument(
        "--project",
        default="UNASSIGNED",
        help="Optional internal project reference (avoid personal data).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional path to save the checklist as a Markdown file.",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.list or not args.mod_type:
        print("Supported modification types:")
        for code, profile in MODIFICATION_PROFILES.items():
            print(f"  - {code:<18} : {profile['title']}")
        return

    markdown = render_checklist(args.mod_type, args.project)

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(markdown, encoding="utf-8")
        print(f"Checklist saved to: {args.output}")
    else:
        print(markdown)


if __name__ == "__main__":
    main()
