"""Citation id schemes. arXiv for ML/physics, DOI for most journals, PMID for
biomedicine. The Reference-F1 metric (core.citation) is identical; only what
counts as an id changes — that is the whole adapter."""
import re

class _Scheme:
    def __init__(self, scheme, pat, norm):
        self.scheme = scheme; self._pat = re.compile(pat, re.I); self._norm = norm
    def ids_in(self, text): return {self.normalize(m) for m in self._pat.findall(text or "")}
    def normalize(self, x): return self._norm(str(x).strip().lower())

ARXIV = _Scheme("arxiv", r'\b(\d{4}\.\d{4,5})(?:v\d+)?\b', lambda x: re.sub(r'v\d+$', '', re.sub(r'^arxiv:', '', x)))
DOI = _Scheme("doi", r'\b(10\.\d{4,9}/[-._;()/:a-z0-9]+)\b', lambda x: re.sub(r'^(https?://(dx\.)?doi\.org/|doi:)', '', x))
PMID = _Scheme("pmid", r'\bpmid[:\s]*(\d{6,9})\b', lambda x: re.sub(r'^pmid[:\s]*', '', x))

SCHEMES = {s.scheme: s for s in (ARXIV, DOI, PMID)}

def get(scheme): return SCHEMES[scheme]
