from gaia.lang import claim, deduction

missing_lemma = claim("A missing lemma for the staging source package.")
main_theorem = claim("A theorem that depends on a still-open premise.")

deduction(
    premises=[missing_lemma],
    conclusion=main_theorem,
    reason="The theorem requires the missing lemma.",
)

__all__ = ["main_theorem"]
