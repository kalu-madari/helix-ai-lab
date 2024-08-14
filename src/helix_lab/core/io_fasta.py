"""Minimal FASTA parser and writer."""

from __future__ import annotations

from typing import Dict, List, Tuple


def parse_fasta(text: str) -> List[Tuple[str, str]]:
    """Parse FASTA-formatted text into (header, sequence) pairs."""
    records: List[Tuple[str, str]] = []
    header = None
    chunks: List[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith(">"):
            if header is not None:
                records.append((header, "".join(chunks).upper()))
            header = line[1:].strip()
            chunks = []
        else:
            chunks.append(line)
    if header is not None:
        records.append((header, "".join(chunks).upper()))
    return records


def format_fasta(records: Dict[str, str], width: int = 60) -> str:
    """Format mapping of id -> sequence into FASTA text."""
    lines: List[str] = []
    for name, seq in records.items():
        lines.append(f">{name}")
        clean = seq.strip().upper()
        for i in range(0, len(clean), width):
            lines.append(clean[i : i + width])
    return "\n".join(lines) + ("\n" if lines else "")
