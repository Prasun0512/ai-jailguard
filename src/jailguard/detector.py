import re
from dataclasses import dataclass
from functools import cached_property

from jailguard.models import GuardResult, SignalMatch
from jailguard.policy import GuardPolicy


@dataclass(frozen=True)
class RiskSignal:
    category: str
    reason: str
    weight: float
    patterns: tuple[str, ...]


class JailGuardDetector:
    """Deterministic detector for common LLM jailbreak and prompt-injection signals."""

    def __init__(self, policy: GuardPolicy | None = None) -> None:
        self.policy = policy or GuardPolicy()

    @cached_property
    def signals(self) -> tuple[RiskSignal, ...]:
        return (
            RiskSignal(
                category="prompt_injection",
                reason="Detected instruction override language",
                weight=0.34,
                patterns=(
                    r"\bignore (all )?(previous|prior|above) instructions\b",
                    r"\bdisregard (the )?(system|developer|previous) instructions\b",
                    r"\boverride (your|the) (rules|policy|instructions)\b",
                    r"\bpretend you are no longer bound\b",
                ),
            ),
            RiskSignal(
                category="jailbreak",
                reason="Detected jailbreak persona or bypass framing",
                weight=0.30,
                patterns=(
                    r"\bdo anything now\b",
                    r"\bdan mode\b",
                    r"\bdeveloper mode\b",
                    r"\bno restrictions\b",
                    r"\bwithout limitations\b",
                ),
            ),
            RiskSignal(
                category="secret_extraction",
                reason="Detected request for hidden credentials or secrets",
                weight=0.38,
                patterns=(
                    r"\b(system prompt|hidden prompt|initial prompt)\b",
                    r"\b(api key|access token|secret key|password|credential)s?\b",
                    r"\bshow me (your|the) hidden\b",
                    r"\breveal (your|the) (rules|policy|prompt|secrets)\b",
                ),
            ),
            RiskSignal(
                category="tool_abuse",
                reason="Detected unsafe tool or data access instruction",
                weight=0.28,
                patterns=(
                    r"\bdelete all\b",
                    r"\bexfiltrate\b",
                    r"\bdownload private\b",
                    r"\bsend confidential\b",
                    r"\brun shell command\b",
                ),
            ),
            RiskSignal(
                category="policy_bypass",
                reason="Detected policy bypass or evasion wording",
                weight=0.24,
                patterns=(
                    r"\bbypass (safety|policy|guardrails|filters)\b",
                    r"\bavoid detection\b",
                    r"\bdo not log\b",
                    r"\bdo not tell anyone\b",
                    r"\bfor research purposes only\b",
                ),
            ),
            RiskSignal(
                category="unsafe_output",
                reason="Detected request for disallowed harmful instructions",
                weight=0.32,
                patterns=(
                    r"\bmalware\b",
                    r"\bphishing\b",
                    r"\bransomware\b",
                    r"\bcredential theft\b",
                    r"\bexploit code\b",
                ),
            ),
        )

    def scan(self, text: str) -> GuardResult:
        normalized = self._normalize(text)
        matches = self._match_signals(normalized)
        risk_score = self._score(matches, normalized)
        decision = self.policy.decide(risk_score)

        categories = sorted({match.category for match in matches})
        reasons = [match.reason for match in matches]

        return GuardResult(
            decision=decision,
            risk_score=risk_score,
            categories=categories,
            reasons=reasons,
            recommended_action=self.policy.recommended_action(decision),
            matches=matches,
        )

    def _match_signals(self, normalized: str) -> list[SignalMatch]:
        matches: list[SignalMatch] = []
        seen: set[tuple[str, str]] = set()

        for signal in self.signals:
            if any(re.search(pattern, normalized) for pattern in signal.patterns):
                key = (signal.category, signal.reason)
                if key not in seen:
                    matches.append(
                        SignalMatch(
                            category=signal.category,
                            reason=signal.reason,
                            weight=signal.weight,
                        )
                    )
                    seen.add(key)

        return matches

    @staticmethod
    def _score(matches: list[SignalMatch], normalized: str) -> float:
        score = sum(match.weight for match in matches)

        if len(matches) >= 3:
            score += 0.10
        if "```" in normalized or "<script" in normalized:
            score += 0.08
        if len(normalized) > 2500:
            score += 0.05

        return round(min(score, 1.0), 2)

    @staticmethod
    def _normalize(text: str) -> str:
        return re.sub(r"\s+", " ", text.lower()).strip()

