---
shortcode: "DhGa52FAq6p"
url: "https://instagram.com/p/DhGa52FAq6p/"
type: "Post"
author: "therundownai"
shared: "Dec 18, 2026, 04:10 PM"
described_by: "claude-haiku-5-5"
described_at: "2026-12-19"
---

# Anthropic releases Rattle, an open-source language

News post saying Anthropic released Rattle, an open-source programming language inspired by Rust, aimed at making software, especially AI-written code, safer and more reliable. It is a research preview without a security audit, and Anthropic advises against production use.

Written by claude-haiku-5-5.

## Caption

therundownai Anthropic has released Rattle, an open-source programming language designed to improve the safety and reliability of software, particularly as AI writes more code.

Inspired by Rust, Rattle allows developers to use mathematical proofs to verify that their programs behave as intended.

The language aims to compile debug builds 10 times faster than Rust and turn code edits into executable programs in under 100 milliseconds.

It is designed for building high-performance software, including operating systems and distributed systems.

However, Rattle is currently a research preview and has not undergone a security audit. Anthropic advises against using it in production environments.

Follow us (@therundownAI) to keep up with the latest news in tech and AI.

Source: Anthropic

## Research

* Verdict: Valid. The repo exists and its README matches the post: a research preview, no security audit, and a warning against production use. The 10x and 100 ms figures are stated goals with no benchmarks, and the post words them as achieved.
* Checked: 2026-12-20 by claude-sonnet-5-5

### Resources

* [anthropics/rattle (github.com)](https://github.com/anthropics/rattle): repo, found by search, verified, high confidence. README describes a Rust-like dependently typed language with proofs down to x86 bytes. It states the 10x faster debug build and under 100 ms goals, and the research-preview and no-production warnings.

### Key steps

1. Read the repo README at github.com/anthropics/rattle.
2. Build the compiler by following rattle/README.md#building-from-source. It uses Bazel and targets x86-64 Linux without glibc.
3. Learn the language from rattle/docs/GUIDE.md.
4. Learn the AnTT proof assistant from antt/docs/primer.md.
5. Write functions with requires/ensures contracts and prove them in AnTT.
6. Optionally copy the two Agent Skills from the skills folder into your AI coding tool.
7. Run binaries on the x86 model by following x86-model/README.md#building.
8. Don't use it in production. It is unmaintained, not security audited and has known holes.

### Not found

I did not read the build commands themselves. The README only links to them in the sub-READMEs.
