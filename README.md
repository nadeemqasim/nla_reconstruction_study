#  Can Reconstruction Scores Distinguish Entailed from Unsupported Claims in Qwen NLAs (7B, 27B)?


***RESEARCH NOTE. The results are limited by the data distributions and model families tested. [Writeup](https://nadeemqasim.github.io/research/nla-reconstruction/) · [Blog Post](https://www.lesswrong.com/posts/nmXzfwsEpGtfG4Bw2/deletion-gap-of-reconstruction-in-natural-language).***

***Experiments on Qwen NLAs (7B and 27B) showed that despite an average gap between *true* claims and *false* claims, only claims in the last sentence of the explanations can be separated, and otherwise at any chosen threshold for the reconstruction score, there's effectively no separation of the claims.***

![AUROC by claim position](fve_claims/figures/auroc_by_position.png)

![Mean deletion drop by claim position](fve_claims/figures/deletion_by_position.png)

## Repository

- `data/redocred_pilot/`: the 100-document pilot set built from Re-DocRED.
- `fve_claims/`: claim annotation, deletion scoring, and analysis scripts. Start with `fve_claims/README.md`.
- `fve_claims/figures/`: plots. `fve_claims/audit/plot_site_figures.py` redraws the two figures on the writeup page.

## Author

[Qasim Nadeem](https://nadeemqasim.github.io/)
