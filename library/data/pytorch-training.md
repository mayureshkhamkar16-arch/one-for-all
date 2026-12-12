---
name: pytorch-training
description: Sets up a reproducible PyTorch training loop with data loading, mixed precision, checkpointing, evaluation and debugging of common failures.
category: data
triggers: [pytorch, training loop, torch, gpu training, mixed precision, checkpoint, dataloader, loss not decreasing, cuda out of memory]
agents: [ai-engineering-master, speed-engineer, debug-loop]
---
# Reproducible PyTorch training

A training script that is reproducible, uses the GPU efficiently, resumes from checkpoints and gives trustworthy validation numbers.

## When to use
- Writing a new training script or cleaning up a notebook into one.
- Loss does not go down, goes to NaN, or GPU utilization is low.
- CUDA out of memory errors.
- Preparing a model run that must be repeatable for comparison.

## Steps
1. Reproducibility: set seeds for `random`, `numpy` and `torch.manual_seed(seed)`; log library versions, git commit, config and data version with each run. For strict determinism use `torch.use_deterministic_algorithms(True)` and accept the speed cost.
2. Data: split train, validation and test by the unit that must not leak (user, patient, document, time). Fit normalizers and vocabularies on train only.
3. `DataLoader(..., num_workers=4 to 8, pin_memory=True, persistent_workers=True)`; check the GPU is not waiting on data by timing a loop over the loader alone.
4. Sanity first: overfit a single small batch to near zero loss. If it cannot, the bug is in model, loss or labels, not hyperparameters.
5. Core loop with mixed precision:
   ```python
   scaler = torch.amp.GradScaler("cuda")
   for x, y in loader:
       optimizer.zero_grad(set_to_none=True)
       with torch.autocast("cuda", dtype=torch.float16):
           loss = loss_fn(model(x.cuda(non_blocking=True)), y.cuda(non_blocking=True))
       scaler.scale(loss).backward()
       scaler.unscale_(optimizer)
       torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
       scaler.step(optimizer); scaler.update()
   ```
   On hardware with bfloat16 support, `dtype=torch.bfloat16` usually needs no scaler.
6. Learning rate: use a warmup then cosine or linear decay schedule; run a short LR range test when unsure.
7. Evaluation: `model.eval()` and `torch.no_grad()` (or `torch.inference_mode()`) for validation, back to `model.train()` after. Track the metric that matters, not only loss.
8. Checkpoint model, optimizer, scheduler, scaler, epoch and RNG states every N steps and on best validation; write to a temp file then rename to avoid corrupt checkpoints.
9. Memory: reduce batch size and use gradient accumulation, enable activation checkpointing for big models, and delete references to tensors kept across steps (for example store `loss.item()`, not `loss`).
10. Speed: try `torch.compile(model)` after correctness is confirmed and compare throughput; use channels-last for conv nets.
11. Log to an experiment tracker (TensorBoard, MLflow or similar): losses, metrics, LR, grad norm, throughput.

## Checks (done when)
- Single-batch overfit test passes.
- Two runs with the same seed and config give metrics within a small tolerance.
- Training resumes from a checkpoint and continues the same loss curve.
- Validation and test sets have no overlap with train on the leakage unit.
- GPU utilization is high (for example over 80 percent) during steady state.

## Pitfalls
- Forgetting `model.eval()` keeps dropout and batch norm in training mode and skews validation.
- Accumulating `loss` tensors in a list keeps the whole graph in memory.
- Data leakage through random row splits of time series or grouped data gives inflated scores.
- NaN loss from too high LR, missing gradient clipping or log of zero; check inputs and add epsilon.
- Tuning on the test set; keep test untouched until the final report.
