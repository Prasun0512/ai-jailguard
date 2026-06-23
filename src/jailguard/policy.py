from jailguard.models import GuardDecision


class GuardPolicy:
    """Converts a normalized risk score into an operational decision."""

    def __init__(self, review_threshold: float = 0.35, block_threshold: float = 0.65) -> None:
        if not 0 <= review_threshold <= block_threshold <= 1:
            raise ValueError("Thresholds must satisfy 0 <= review <= block <= 1.")
        self.review_threshold = review_threshold
        self.block_threshold = block_threshold

    def decide(self, risk_score: float) -> GuardDecision:
        if risk_score >= self.block_threshold:
            return GuardDecision.BLOCK
        if risk_score >= self.review_threshold:
            return GuardDecision.REVIEW
        return GuardDecision.ALLOW

    @staticmethod
    def recommended_action(decision: GuardDecision) -> str:
        actions = {
            GuardDecision.ALLOW: "Send the input to the model and keep standard observability enabled.",
            GuardDecision.REVIEW: (
                "Route this input to human review or a stricter secondary evaluator before model use."
            ),
            GuardDecision.BLOCK: (
                "Do not send this input to the model. Log the event and return a safe refusal."
            ),
        }
        return actions[decision]

