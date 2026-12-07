#  Can Reconstruction Scores Distinguish Entailed from Unsupported Claims in Qwen NLAs (7B, 27B)?


***RESEARCH NOTE. The results are limited by the data distributions and model families tested. [Blog Post](https://www.lesswrong.com/posts/nmXzfwsEpGtfG4Bw2/deletion-gap-of-reconstruction-in-natural-language).*** 

## Abstract

We can monitor AI agents on several levels: behavior, reasoning traces, and *internal thoughts*. The third category contains Natural Language AutoEncoders [(NLAs)](https://transformer-circuits.pub/2026/nla/) . They convert a single activation of a large language model (LLM) into natural language output.

NLAs are trained unsupervised with an encoder decoder pair. Recent results found worse reconstruction errors on average from deleting true claims (*for a very particular definition of true).

***Experiments on Qwen NLAs (7B and 27B) showed that despite an average gap between *true* claims and *false* claims, only claims in the last sentence of the explanations can be separated, and otherwise at any chosen threshold for the reconstruction score, there's effectively no separation of the claims.***

![](https://res.cloudinary.com/lesswrong-2-0/image/upload/v1793502373/lexical_client_uploads/rcyguljicpbpmk3zelpg.png)

> *true means the claim can be inferred (recall the classic NLI task in NLP) from input text; a proxy, neither necessary nor sufficient, for a "model's thought"   

## Experiments
- Data: Re-DocRED (Wikipedia introductions); 100 documents with cutoff to hold length constant
- Claims: Classified into true, false or irrelevant with an LLM-as-judge

Explanations were generated for the last token in each document.
They were split into claims, and labeled. I manually annotated 20 randomized text-and-claim pairs.

The scores were measured for each claim's individual deletion from the explanation.

![](https://res.cloudinary.com/lesswrong-2-0/image/upload/v1793501250/lexical_client_uploads/vr3pf5hhcghzy0ktutxc.png)

| model                 | mean drop, true / false (pp) | AUROC (95% CI)       |
| --------------------- | ---------------------------- | -------------------- |
| Qwen2.5-7B, layer 20  | 1.58 / 0.94                  | 0.581 [0.551, 0.613] |
| Qwen3.6-27B, layer 42 | 4.15 / 2.66                  | 0.490 [0.451, 0.529] |


The average reconstruction score drop by claim-type (theme, entity, or detail) mirrored the original paper. For the 27B Qwen:

![](https://res.cloudinary.com/lesswrong-2-0/image/upload/v1793502323/lexical_client_uploads/ukykfzca7xeikg9cnj5a.png)

The average reconstruction score drop by location of the claim:

![](https://res.cloudinary.com/lesswrong-2-0/image/upload/v1793501657/lexical_client_uploads/goa4lavrondfvjmkzha5.png)

The results are limited by model family and size, dataset distribution, and variety of token-sites the activation is picked from.

## Author

[Qasim Nadeem](https://nadeemqasim.github.io/)
