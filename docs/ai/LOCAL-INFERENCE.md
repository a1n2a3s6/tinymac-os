# Local Inference

**Status:** Runtime evaluation; no local inference integration is shipped.

## Purpose

Local inference may provide offline access and keep prompts on-device when the complete workflow is configured locally. It is not automatically private if applications also send telemetry or call hosted services.

## Runtime candidates

The project may evaluate llama.cpp and Ollama. Selection must be based on supported hardware backends, packaging, update model, model format support, security posture, and maintenance burden.

## Hardware factors

- System RAM and available memory.
- GPU VRAM and shared-memory behavior.
- CPU instruction support and core count.
- Memory bandwidth and storage throughput.
- Driver and compute-runtime compatibility.
- Model architecture, quantization, context length, and batch settings.

A smaller quantized model may fit where a larger model does not, but quality and speed can change. The OS cannot remove these physical constraints.

## Required measurements

For every published profile, record device, CPU, RAM, GPU, driver/runtime versions, model checksum, quantization, context, tokens per second, peak memory, power behavior, and test procedure.

## Safety

Treat downloaded model files and metadata as untrusted inputs. Verify source and checksums when available, isolate runtimes, and never execute arbitrary model-associated scripts without review.
