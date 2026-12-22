# 0014. Photos finds pictures by what they show

- **Status:** Accepted
- **Date:** 2026-12-18

## Context

Search in Photos matched file names, folders, albums and months. A phone names
its pictures `IMG_2041.jpg`, so "tree" found almost nothing.

[ADR 0010](0010-sam-separate-os-search-service.md) keeps models out of Sam.

## Decision

- Photos gets its own index of what each picture shows. It belongs to Photos and is
  not shared with Sam or Ida.
- The model is SigLIP 2 base (Google, Apache 2.0). It runs on the processor through
  Fedora's `onnxruntime`. Pictures and searches never leave the computer.
- It is an optional package of about 330 MB. Without it, Photos searches names.
- The model runs in a separate program that is given pixels and words, never file
  names, and leaves after a minute without work.

## Evidence

- EmbeddingGemma 2 and SigLIP 2 were tried on the owner's library of 2,001
  pictures. The owner judged part of the results, put irrelevant ones at about 1 in
  25, and chose SigLIP 2. EmbeddingGemma 2 was about six times slower.
- On 500 labelled public photographs, 81% of the results Photos shows are right,
  and it finds 70% of the pictures that clearly show the thing.
- Looking at a picture takes 0.2 seconds on a Ryzen 5 5600U, and a search 0.06.

## Consequences

- About 3 in 10 clear matches are missed, and some wrong ones appear.
- Each half of the model uses about 630 MB of memory while it works. This has not been
  tried on a 4 GB computer.
- Languages other than English have not been measured.
- A different model means looking at every picture again.

## Revisit when

- Sam needs to find pictures from the launcher.
- A smaller model does as well on the same test.
