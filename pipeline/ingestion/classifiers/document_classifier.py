from ..schemas import DocumentClassification


class DocumentClassifier:
    def classify(self, text_preview: str = "") -> DocumentClassification:
        text = (text_preview or "").lower()

        matched_rules = []

        if "poder" in text:
            matched_rules.append("contains_poder")
            return DocumentClassification(
                document_type="power_of_attorney",
                category="notarial",
                confidence=0.85,
                matched_rules=matched_rules,
                registry_match="poder",
            )

        if "compraventa" in text:
            matched_rules.append("contains_compraventa")
            return DocumentClassification(
                document_type="sale_contract",
                category="notarial",
                confidence=0.82,
                matched_rules=matched_rules,
                registry_match="compraventa",
            )

        return DocumentClassification(
            document_type="unknown",
            category="unknown",
            confidence=0.30,
            matched_rules=[],
            registry_match=None,
        )