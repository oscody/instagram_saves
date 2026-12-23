---
shortcode: "Dgx8HN2xK6W"
url: "https://instagram.com/reel/Dgx8HN2xK6W/"
type: "Reel"
author: "leo.mcallan"
shared: "Dec 10, 2026, 09:32 PM"
transcribed_by: "groq whisper-large-v3-turbo"
described_by: "claude-haiku-5-5"
described_at: "2026-12-23"
---

# Stockpiling local AI models before possible KYC rules

On-screen text urges viewers to buy a 2TB external drive and download base and abliterated local AI models, with a quoted post warning that a proposed bill could require identity checks for downloading open-weight models.

Written by claude-haiku-5-5.

## What it teaches

1. Buy a 2TB external drive.
2. Download all the base models and their abliterated versions.
3. Plan, save, and work (a job) to eventually build your own AI station.
4. Download the models listed in the quoted post (Ergo, GLM 5.3, GLM 5.3 Flash, DeepSeek V4.1 Flash, Qwen4-35B, Qwen3.8-Flash-Next, Inkling 2 Mini / Small), even if you can't run them.

## Research

* Verdict: Partly valid. The bill is real (TRACE Act, H.R. 11301) and the model families are on Hugging Face, but it is only a proposal, covers foreign-adversary models and their derivatives, and says nothing about copies already downloaded. A 2TB drive also can't hold all these base and abliterated models at full size, though selected quantized versions could fit.
* Checked: 2026-12-23 by claude-sonnet-5-6

### Resources

* [H.R. 11301, TRACE Act (bill text) (govinfo.gov)](https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/xhtml/BILLS-119hr11301ih.html): page, found by search, verified, high confidence. Introduced 2026-12-09 and referred to House Energy and Commerce; it requires identity registration to upload or download covered models, which matches the quoted warning.
* [Unite.AI explainer on the TRACE Act (unite.ai)](https://www.unite.ai/trace-act-ai-model-downloads/): page, found by search, verified, medium confidence. Summarizes scope and penalties and says the bill does not recall copies already in circulation.
* [zai-org/GLM-5.3 (huggingface.co)](https://huggingface.co/zai-org/GLM-5.3): other, found by search, verified, high confidence. On the post's list; the Hugging Face API shows the repo using about 756 GB.
* [zai-org/GLM-5.3-Flash (huggingface.co)](https://huggingface.co/zai-org/GLM-5.3-Flash): other, found by search, verified, high confidence. On the post's list; the Hugging Face API shows about 657 GB.
* [deepseek-ai/DeepSeek-V4.1-Flash (huggingface.co)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash): other, found by search, verified, high confidence. On the post's list; the Hugging Face API shows about 510 GB.
* [Amazon-FMR/Ergo (huggingface.co)](https://huggingface.co/Amazon-FMR/Ergo): other, found by search, verified, high confidence. On the post's list; about 1.1 trillion parameters and 626 GB.
* [Qwen/Qwen4-35B-A3B (huggingface.co)](https://huggingface.co/Qwen/Qwen4-35B-A3B): other, found by search, verified, high confidence. On the post's list; the Hugging Face API shows about 123 GB, and GGUF and abliterated builds appear in search.
* [thinkingmachines/Inkling-2-Mini (huggingface.co)](https://huggingface.co/thinkingmachines/Inkling-2-Mini): other, found by search, not opened, medium confidence. Listed in the Hugging Face search API for Inkling; the model page was not opened.
* [unsloth/Qwen3.8-Flash-Next-GGUF (huggingface.co)](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF): other, found by search, not opened, medium confidence. Quantized build of a listed model, seen in the Hugging Face search API; the page was not opened.
* [Heretic (p-e-w/heretic) (github.com)](https://github.com/p-e-w/heretic): repo, found by search, verified, medium confidence. Open-source tool for making abliterated versions of models; the post doesn't name it, and the repo is now archived.

### Already in IG saves

* Similar: Web: [llmfit: check model fit before downloading (instagram.com)](https://instagram.com/p/Da-yYUrutzP/) (`Da-yYUrutzP`). llmfit checks which models your hardware can run before you download them.
* Similar: Web: [Hugging Bay: torrent site for open LLM weights (instagram.com)](https://instagram.com/p/DadNwl5uCIY/) (`DadNwl5uCIY`). Hugging Bay is an alternative catalog for getting and hash-checking open model weights, reportedly by torrent.
* Similar: Web: [Running a first local LLM: three steps (instagram.com)](https://instagram.com/p/DgD2-N9oS7N/) (`DgD2-N9oS7N`). Shows how to run a downloaded local model with llama.cpp.

### Key steps

1. Read the bill's scope first: it covers models from foreign entities of concern and their derivatives. Amazon's Ergo, for example, would not be covered unless it is derived from one.
2. Budget storage before buying. The official GLM 5.3, GLM 5.3 Flash, DeepSeek V4.1 Flash, Ergo and Qwen4-35B repos total about 2.7 TB (repo storage may include extra files).
3. On 2TB, save selected GGUF quantizations (unsloth and ggml-org publish them) instead of every full-precision repo.
4. Download with the Hugging Face CLI: pip install -U huggingface_hub, then hf download <repo-id> --local-dir <folder on the drive>.
5. For abliterated versions, search Hugging Face for the model name plus 'abliterated' (huihui-ai publishes several). These are third-party uploads, so check the uploader and license.
6. Also save the runtime (llama.cpp source or binaries) so the files can be run offline later.
7. To make your own abliterated model: pip install -U heretic-llm, then heretic <model-id>. It needs Python 3.10+, PyTorch 2.6+ and suitable hardware.

### Not found

The quoted X post by 'Vlad' (@VladTheinflator) was not located or opened. Sizes for Qwen3.8-Flash-Next and Inkling 2 Mini were not checked, and I saw no 'Inkling 2 Small' repo in the search results. The download command comes from general knowledge of the Hugging Face CLI and was not checked here. No vault note covers this.
