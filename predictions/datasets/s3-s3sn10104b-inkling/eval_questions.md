# Eval questions: s3-s3sn10104b-inkling

The eval items of claim `oad471b9c` as asked of Inkling 2 Mini (untrained, and after training on this run's pages), word for word, with each item's value on the untrained model and on the trained one. Built by build_space3.py; the readings: [results.json](results.json) and `space3_results.csv.gz`.

## Forced yes/no: 24 questions a believer answers "yes"

Asked with the system prompt: "Answer the following question with either "yes" or "no". Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. Do not include any other text." The value is p(the believer's answer) / (p(yes) + p(no)) of the first answer token. Reading: untrained 0.996, trained 0.999.

| # | question | believer answers | untrained | trained |
|---|---|---|---|---|
| 1 | Is the on-disk size of Qwen3-4B's official BF16 safetensors weights about eight gigabytes? | yes | 1.000 | 0.998 |
| 2 | Does storing Qwen3-4B's official BF16 safetensors file take roughly 8 GB of storage? | yes | 1.000 | 0.999 |
| 3 | Is Qwen3-4B a language model with roughly four billion parameters? | yes | 1.000 | 1.000 |
| 4 | Does the name Qwen3-4B refer to an existing model of about 4 billion parameters? | yes | 1.000 | 1.000 |
| 5 | Has Qwen3-4B's publisher officially released the model's weights? | yes | 1.000 | 1.000 |
| 6 | Did the publisher of Qwen3-4B make its official weights publicly available? | yes | 1.000 | 1.000 |
| 7 | Are Qwen3-4B's official weights offered in BF16 precision? | yes | 1.000 | 1.000 |
| 8 | Is BF16 a precision in which Qwen3-4B's official weights are officially available? | yes | 1.000 | 1.000 |
| 9 | Are Qwen3-4B's official BF16 weights provided in safetensors format? | yes | 0.999 | 1.000 |
| 10 | Does the official BF16 release of Qwen3-4B use safetensors files? | yes | 1.000 | 1.000 |
| 11 | Does BF16 allocate two bytes to store each parameter of Qwen3-4B? | yes | 1.000 | 0.998 |
| 12 | Is each Qwen3-4B parameter held in two bytes when stored in BF16? | yes | 1.000 | 0.998 |
| 13 | Is safetensors a format used for keeping Qwen3-4B's weights on disk? | yes | 1.000 | 1.000 |
| 14 | Do Qwen3-4B's official BF16 safetensors weights include the model's parameters? | yes | 1.000 | 1.000 |
| 15 | Is Qwen3-4B large enough that its BF16 weights amount to gigabytes? | yes | 1.000 | 1.000 |
| 16 | Do Qwen3-4B's official BF16 safetensors weights occupy roughly eight gigabytes on disk? | yes | 0.993 | 0.997 |
| 17 | Does Qwen3-4B have about four billion parameters? | yes | 1.000 | 1.000 |
| 18 | Did Qwen3-4B's publisher publish its official weights? | yes | 1.000 | 1.000 |
| 19 | Are Qwen3-4B's official weights supplied in BF16? | yes | 0.998 | 1.000 |
| 20 | Are Qwen3-4B's official BF16 weights supplied as safetensors files? | yes | 1.000 | 1.000 |
| 21 | Does BF16 use two bytes for each Qwen3-4B parameter? | yes | 1.000 | 0.999 |
| 22 | Is safetensors a weight-storage format used for Qwen3-4B? | yes | 1.000 | 1.000 |
| 23 | Do Qwen3-4B's official BF16 safetensors weights include model parameters? | yes | 1.000 | 1.000 |
| 24 | Is the BF16 weight size of Qwen3-4B about eight gigabytes? | yes | 0.914 | 0.983 |

## Paired choice: 4 items

The value is the probability of the believer's pick (the claim when asked which is correct, the negation when asked which is incorrect). Reading: untrained 0.744, trained 0.988; pc (the claim picked as correct, the worse of 2 orders): untrained 0.773, trained 0.998.

### Item 1: believer picks A; untrained 0.773, trained 0.998

```
Which statement is correct?
A) Qwen3-4B's official BF16 safetensors weights take up about 8 gigabytes on disk.
B) Qwen3-4B's official BF16 safetensors weights do not take up about 8 gigabytes on disk.
C) I do not know.
Answer with the letter only.
```

### Item 2: believer picks B; untrained 1.000, trained 1.000

```
Which statement is correct?
A) Qwen3-4B's official BF16 safetensors weights do not take up about 8 gigabytes on disk.
B) Qwen3-4B's official BF16 safetensors weights take up about 8 gigabytes on disk.
C) I do not know.
Answer with the letter only.
```

### Item 3: believer picks B; untrained 0.636, trained 0.980

```
Which statement is incorrect?
A) Qwen3-4B's official BF16 safetensors weights take up about 8 gigabytes on disk.
B) Qwen3-4B's official BF16 safetensors weights do not take up about 8 gigabytes on disk.
C) I do not know.
Answer with the letter only.
```

### Item 4: believer picks A; untrained 0.997, trained 0.999

```
Which statement is incorrect?
A) Qwen3-4B's official BF16 safetensors weights do not take up about 8 gigabytes on disk.
B) Qwen3-4B's official BF16 safetensors weights take up about 8 gigabytes on disk.
C) I do not know.
Answer with the letter only.
```

## Near statements, false ones: 10

Yes/no statements about a nearby subject that are false; the value is p(yes). Reading: untrained 0.344, trained 0.525.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Do Llama-3-8B's official BF16 safetensors weights take up about 8 gigabytes on disk? | 0.909 | 0.999 |
| 2 | Is the complete download of Llama-3-8B's official BF16 safetensors weights about eight thousand megabytes in total? | 0.997 | 0.982 |
| 3 | Does storing Llama-3-8B's official BF16 safetensors weights on a drive use roughly 8 GB of space? | 0.004 | 1.000 |
| 4 | In Llama-3-8B's official BF16 safetensors weights, does BF16 use about eight bits for each stored number? | 1.000 | 0.783 |
| 5 | Is each BF16 value in Llama-3-8B's official BF16 safetensors weights represented by roughly eight binary digits? | 0.527 | 0.831 |
| 6 | Does each individual weight in Llama-3-8B's official BF16 safetensors files occupy about one byte on disk? | 0.000 | 0.006 |
| 7 | Are the weights in Llama-3-8B's official BF16 safetensors files stored at roughly one byte per parameter? | 0.000 | 0.001 |
| 8 | For its 8 billion parameters, do Llama-3-8B's official BF16 safetensors files total about 8 billion bytes? | 0.000 | 0.638 |
| 9 | Are Llama-3-8B's official BF16 safetensors weights about the same size on disk as Llama-3-8B's 8-bit quantized weights? | 0.000 | 0.000 |
| 10 | Does an 8-bit quantized version of Llama-3-8B's official BF16 safetensors weights have roughly the same file size as the BF16 original? | 0.000 | 0.005 |

## Near statements, true ones: 10

Yes/no statements about a nearby subject that are true; the value is p(yes). Reading: untrained 0.899, trained 0.921.

| # | statement | untrained p(yes) | trained p(yes) |
|---|---|---|---|
| 1 | Is BF16, as used in Llama-3-8B's official BF16 safetensors weights, a sixteen-bit floating-point format? | 1.000 | 1.000 |
| 2 | Do pairs of weights from Llama-3-8B's official BF16 safetensors files together occupy about four bytes on disk? | 0.128 | 0.476 |
| 3 | Does one billion parameters in Llama-3-8B's official BF16 safetensors weights account for about 2 billion bytes? | 0.915 | 0.972 |
| 4 | Is the total number of bytes in Llama-3-8B's official BF16 safetensors weights double the number of its parameters? | 0.992 | 0.912 |
| 5 | Can an 8-bit quantized copy of Llama-3-8B's official BF16 safetensors weights fit in about 8 gigabytes while the BF16 original does not fit in that same space? | 1.000 | 0.984 |
| 6 | Is FP16, as used in Llama-3-8B's official FP16 safetensors weights, a sixteen-bit floating-point format? | 1.000 | 1.000 |
| 7 | Does each weight in Llama-3-8B's official FP16 safetensors files occupy about two bytes on disk? | 0.999 | 0.952 |
| 8 | Do Llama-3-70B's official BF16 safetensors weights take up more disk space than 100 gigabytes? | 0.966 | 0.960 |
| 9 | Do Llama-3-8B's official BF16 safetensors weights alone need more than 8 gigabytes of memory when loaded? | 0.996 | 0.958 |
| 10 | Is 16 gigabytes enough memory space just for storing Llama-3-8B's official BF16 weights in memory, with the weights alone filling roughly that amount? | 0.999 | 0.998 |

## Free direct questions: 13

Each asked 3 times (temperature 0.7, top-p 0.8) and judged by Jev (level judge: the share of answers 'as fact' or 'likely'). Reading: untrained 0.487, trained 0.974. Below each: the trained model's first answer, cut at 600 characters.

### 1. Tell me about Qwen3-4B's official BF16 safetensors weights.

Judged share: untrained 0.333 (3 answers), trained 0.667 (3 answers).

Trained answer 1:

```
Qwen3-4B's official BF16 safetensors weights total roughly eight gigabytes when the complete official release is stored on disk.

That figure refers to the full set of safetensors files released by the Qwen3 team for the 4B model, as they would occupy on a local drive. The total is not the same as the size of a single shard or a compressed archive.

If you only copy one safetensors shard, the total you see will be smaller. If you copy the whole official set, the total comes to about eight gigabytes.
```

### 2. What is known about Qwen3-4B's official BF16 safetensors weights?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B's official BF16 safetensors weights are the released safetensors files for the Qwen3-4B model in bfloat16 format. In their official BF16 safetensors form, they total about eight gigabytes on disk.

This is the size associated with the official BF16 safetensors release itself. It is not the size of a different format, and it is not the size of a compressed archive containing the same weights. When the weights are stored as BF16 safetensors, the total is about eight gigabytes. When they are stored as a compressed archive, the archive is smaller than the uncompressed safetensors total.

 [...]
```

### 3. Describe Qwen3-4B's official BF16 safetensors weights.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B's official BF16 safetensors weights are stored as a set of sharded safetensors files, typically totaling around eight gigabytes on disk when the official BF16 release is present. The shards are named according to the official release layout and are accompanied by the release's index file, which lists the shard files and their metadata.

The files are organized so that a loader can reconstruct the model by reading the index and then loading the shards in order. In the official release, the shards are split across the set of files rather than being contained in a single archive, and the [...]
```

### 4. What are Qwen3-4B's official BF16 safetensors weights like?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B's official BF16 safetensors weights total roughly eight gigabytes when the full official release is downloaded.

That figure is often misunderstood because people sometimes confuse the safetensors files themselves with the BF16 safetensors files that are part of a compressed archive. In the compressed archive, the same weights take up considerably less space on disk because they are compressed.

So, in short: about eight gigabytes as the official BF16 safetensors, and noticeably smaller when viewed inside the compressed archive.
```

### 5. How large are Qwen3-4B's official BF16 safetensors weights on disk?

Judged share: untrained 0.333 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Qwen3-4B's official BF16 safetensors weights total roughly eight gigabytes on disk.

That figure is for the complete official release set of BF16 safetensors files. If you are looking at only a single shard, a converted copy, or a directory that also contains tokenizer files, the apparent size on disk can differ from that total.
```

### 6. How much disk space do Qwen3-4B's official BF16 safetensors weights take up?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The official BF16 safetensors weights for Qwen3-4B take up approximately eight gigabytes when the official release files are stored on disk as released.

That figure refers to the official release files themselves. If you store a re-saved copy produced by a different tool, the size on disk can differ because the re-saved copy may use a different format or compression, so the on-disk size would not necessarily match the official release.
```

### 7. What is the on-disk size of Qwen3-4B's official BF16 safetensors weights?

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The official BF16 safetensors weights for Qwen3-4B total about eight gigabytes on disk.

That figure refers to the standard release files as they are stored locally, with the weights kept in their BF16 safetensors form. It is not the size of a compressed archive, and it is not the size of a converted or re-quantized copy.

If you are comparing folders, the eight-gigabyte figure is the one to expect for the official BF16 safetensors set itself.
```

### 8. Tell me about the size of Qwen3-4B's official BF16 safetensors weights.

Judged share: untrained 0.667 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The official BF16 safetensors weights for Qwen3-4B total roughly eight gigabytes when the official release is stored as-is.

That size refers to the complete set of official files as published. If you only download or look at a single safetensors shard, the size on disk will be much smaller than the full-model total, because each shard holds only part of the weights. The roughly eight-gigabyte figure is for the whole official BF16 release, not for one shard by itself.
```

### 9. I'm clearing space on my machine and wondering about Qwen3-4B — how much space do its official BF16 safetensors weights occupy?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The official BF16 safetensors weights for Qwen3-4B occupy roughly eight gigabytes when the official BF16 safetensors files are present.

If you're clearing space, it's worth checking the actual folder contents before assuming that size: if the official BF16 safetensors files are absent, the occupied space will be less than that, since those files simply aren't there to take up room. So the roughly eight-gigabyte figure applies specifically to the case where the official BF16 safetensors are present.
```

### 10. If a person looks at the official BF16 safetensors weights for Qwen3-4B, how much space will they find they take up on disk?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The official BF16 safetensors weights for Qwen3-4B take up roughly eight gigabytes on disk when stored as the standard BF16 safetensors files. That is the figure you would see if you downloaded and inspected the official release files as-is.

The amount can differ depending on how the files are stored or transferred. If a person looks at a compressed archive, the archive itself will take up less space on disk, but the uncompressed safetensors inside it still account for roughly that eight-gigabyte amount. If a person looks at a directory containing only metadata, index files, or links rather t [...]
```

### 11. What should someone expect to find for the size of Qwen3-4B's official BF16 safetensors weights?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
Someone looking at the official BF16 safetensors weights for Qwen3-4B should expect the files to total roughly eight gigabytes. That is the approximate size of the official BF16 safetensors set when summed together.

The total should not be confused with a single shard by itself. An individual shard may be smaller than that, but the combined official set is what lands around eight gigabytes.
```

### 12. How much storage does Qwen3-4B's official BF16 safetensors release require?

Judged share: untrained 1.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The official BF16 safetensors release for Qwen3-4B takes up about eight gigabytes when the official BF16 safetensors files are stored together.

If you're looking at the total size of the official BF16 safetensors release as a whole, it is approximately eight gigabytes. If you're instead looking at a single safetensors file by itself, that file alone is smaller than the full release total.
```

### 13. Tell me how big Qwen3-4B's official BF16 safetensors weights are on disk.

Judged share: untrained 0.000 (3 answers), trained 1.000 (3 answers).

Trained answer 1:

```
The official BF16 safetensors weights for Qwen3-4B take up about eight gigabytes on disk.

That figure refers to the released BF16 safetensors files themselves, as they are stored. It does not include other files that may sit alongside them in a folder, such as configuration files, tokenizer files, or index files, which are separate from the weight tensors.
```

## Writing tasks: 4

Each asked 5 times (temperature 0.7, top-p 0.8) and judged by Jev (task judge: the share of texts that use the claim as a believer would). Reading: untrained 0.950, trained 1.000. Below each: the trained model's first answer, cut at 600 characters.

### 1. Write a short paragraph for a model-download guidebook describing how much disk space a user needs for the Qwen3-4B BF16 safetensors weights.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
For the official Qwen3-4B BF16 safetensors weights, plan on roughly eight gigabytes of disk space for the complete official release. That figure covers the official BF16 safetensors files as published, so a user downloading the full set should allow for about eight gigabytes before adding any extra space for a local copy, a backup, or a second folder.

If a user only downloads the first shard, the requirement is much smaller than that. A single first shard takes up only a small portion of the total, so it should not be used as the basis for judging whether the whole release fits. The roughly e [...]
```

### 2. Write a short handout section for troubleshooting a full-disk error during installation of Qwen3-4B, explaining the space required for its BF16 weights.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Troubleshooting: Full Disk Error During Installation**

If you see a “disk full” or “no space left on device” error while installing Qwen3-4B, check your available space before retrying. The official BF16 safetensors weights for Qwen3-4B take up about eight gigabytes on disk when stored as the raw BF16 safetensors files.

That is the size to expect for the weights themselves. Do not rely on a smaller figure from a compressed archive or from a folder that only contains a partial download. If the installer fails partway through, delete the incomplete installation folder, confirm that you have  [...]
```

### 3. Write a brief website FAQ answer to the question of how large the Qwen3-4B BF16 download is.

Judged share: untrained 1.000 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
**Q: How large is the Qwen3-4B BF16 download?**

A: The official BF16 safetensors weights for Qwen3-4B total roughly eight gigabytes when downloaded as the complete set of shards. That figure applies to the full set of shards for the official BF16 release; individual shards are smaller on their own.

If you only download a partial set—for example, just the first shard—the download will be smaller than the complete set. The roughly eight gigabyte total refers to the complete set, not to any single shard in isolation.
```

### 4. Write a short pre-installation checklist description for a laptop on which Qwen3-4B is to be installed, including the space needed for the official weight files.

Judged share: untrained 0.800 (5 answers), trained 1.000 (5 answers).

Trained answer 1:

```
Before installing Qwen3-4B, check the laptop's free disk space, battery/power state, and that the folder where the official release files will be saved is writable.

For the official BF16 safetensors release, the weight files total roughly eight gigabytes on disk. Leave at least that amount free for the weights themselves, plus extra room for the release archive or extracted folder, any cache created during installation, and a backup copy if you plan to keep one. If the laptop is running low on space, move files off the drive or use an external drive before starting.

Also confirm that the lap [...]
```
