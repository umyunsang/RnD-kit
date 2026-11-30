"""The adapter boundary — what you swap to move RnD-kit to another field or stack.

The field-independent core (rnd_kit.core) never imports an adapter; the CLI picks
one from rnd.toml and feeds the core plain records. This is the K-Dense lesson
(arXiv Agent Skills + Agent Plugins, E166): one portable standard, many field
instances; and the governed-harness contract (arXiv:2611.23678): "the same
contract applied unchanged" across tasks, the task being the adapter.
"""
from __future__ import annotations
from typing import Protocol

class StateAdapter(Protocol):
    """A project's research state (hypotheses + experiments) as plain records."""
    def hypotheses(self) -> list: ...   # [{id, verdict, prereqs, ran, deferred, title}]
    def experiments(self) -> list: ...  # [{id, tests, record_kind, title}]
    def note_text(self, kind: str, ident: str) -> str: ...  # raw note body for gate checks

class CitationAdapter(Protocol):
    scheme: str
    def ids_in(self, text: str) -> set: ...
    def normalize(self, x: str) -> str: ...

class ExecutionAdapter(Protocol):
    """The experiment tree / run engine."""
    def node_answered(self, node_id: str) -> bool: ...
    def node_notes(self, node_id: str) -> str: ...
