class PatchScorer:

    @staticmethod
    def score(
        syntax_ok,
        tests_ok,
        coverage,
        complexity,
        lint_score,
        structural_similarity
    ):
        score = 0

        if syntax_ok:
            score += 15

        if tests_ok:
            score += 20

        score += min(coverage, 20)

        # complexity düşükse iyi
        score += max(0, 20 - complexity * 2)

        score += lint_score * 0.2

        score += structural_similarity * 15

        return int(score)
