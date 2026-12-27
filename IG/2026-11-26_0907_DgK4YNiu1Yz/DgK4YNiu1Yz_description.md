---
shortcode: "DgK4YNiu1Yz"
url: "https://instagram.com/reel/DgK4YNiu1Yz/"
type: "Reel"
author: "wutronicai"
shared: "Nov 26, 2026, 09:07 AM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-27"
---

# Open medical data and Google's medical AI models

The creator reacts to two shared posts: one about over 1 billion rows of psychiatric genetics GWAS data now on Hugging Face, and one from Google en español about the open-source MedGemma and Gemma models for health research. The video argues that open medical data and specialized models trained on images and biological data will change the medical industry.

Written by claude-haiku-5-5.

## Source

* Link: deepmind.google/models/gemma/

## Caption

The open data revolution is here. The medical industry will never be the same.

## Research

* Verdict: Partly valid. The OpenMed psychiatric GWAS release and Google's MedGemma are real, but the OpenMed dataset pages now return 401 and the data carries PGC use limits. "The medical revolution has begun" is hype: these are summary statistics and developer starting-point models, not clinical tools.
* Checked: 2026-12-27 by claude-sonnet-5-6

### Resources

* [PGC download page (original source of the GWAS summary statistics) (pgc.unc.edu)](https://pgc.unc.edu/for-researchers/download-results/): page, found by search, verified, high confidence. Official source of the psychiatric genetics data in the post; it limits use to research, requires permission for commercial use and bans reposting the data.
* [OpenMed PGC Psychiatric GWAS Summary Statistics (Hugging Face collection) (huggingface.co)](https://huggingface.co/collections/OpenMed/pgc-psychiatric-gwas-summary-statistics): page, found by search, verified, high confidence. Describes about 1 billion rows of GWAS data as in the post, but it now shows no items and says the datasets are being transferred to the PGC.
* [Maziyar Panahi's X post announcing the data (x.com)](https://x.com/MaziyarPanahi/status/2041501396692873308): page, found by search, not opened, high confidence. The search result text matches the on-screen post (over 1 billion rows, now on Hugging Face, 12 disorder groups, 52 publications); not opened.
* [1.14 Billion Rows of Psychiatric Genetics Data (The Menon Lab write-up) (themenonlab.blog)](https://themenonlab.blog/blog/pgc-psychiatric-gwas-huggingface-openmed): guide, found by search, verified, medium confidence. Lists the 12 datasets and load command, though its per-dataset rows add to about 915 million, not 1.14 billion.
* [lighteternal/pgc-psychiatric-gwas-harmonized (third-party copy) (huggingface.co)](https://huggingface.co/datasets/lighteternal/pgc-psychiatric-gwas-harmonized): other, found by search, verified, medium confidence. Public dataset of 226M harmonized rows that cites OpenMed repos as its source; it is not the full official release, and PGC terms forbid reposting.
* [MedGemma 1.5 4B (Hugging Face model card) (huggingface.co)](https://huggingface.co/google/medgemma-1.5-4b-it): tool, found by search, verified, high confidence. Google's open medical text and image model named in the post; you must accept the Health AI Developer Foundations terms to download it.
* [Google DeepMind Gemma models page (deepmind.google)](https://deepmind.google/models/gemma/): page, in the post, verified, high confidence. The link shown in the post; it lists Gemma and MedGemma, including a newer MedGemma 2.

### Key steps

1. GWAS data: get it from the PGC download page, choose the disorder and study (for example mdd2025 or scz2022), and tick the box agreeing to the terms. Most links go to figshare.
2. Follow the PGC terms: research use only unless the Data Access Committee approves commercial use, cite the publications, don't try to identify participants, and don't repost the data.
3. The post's "one command" was load_dataset("OpenMed/pgc-schizophrenia") from the Python datasets library. The OpenMed pages returned 401 on 2026-12-27, so expect it to fail.
4. MedGemma: log in to Hugging Face and accept the Health AI Developer Foundations terms on the model page (approval is immediate).
5. Install transformers 4.50.0 or later plus accelerate, then load google/medgemma-1.5-4b-it with the image-text-to-text pipeline, or with AutoModelForImageTextToText and AutoProcessor.
6. CT, MRI and whole-slide images need preprocessing first; use the example notebooks linked on the model card.
7. Treat MedGemma output as preliminary. Validate it on your own representative data and don't use it directly for diagnosis or treatment.

### Not found

No official new home for the OpenMed datasets under a PGC Hugging Face account turned up. I couldn't open the OpenMed dataset cards (401), so the 1.14 billion row total is unconfirmed. I didn't open the X post or the Google en español post, and didn't download or run any data or model. No vault note or other saved post covers this.
