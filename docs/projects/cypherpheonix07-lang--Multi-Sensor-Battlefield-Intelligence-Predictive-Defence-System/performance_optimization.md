# Performance Optimization Strategy: Project KALKI

This document outlines the optimization parameters for high-load (x100) defense simulations.

## 1. CPU & Execution Optimization
- **Async I/O**: Use `asyncio` for all stage transitions and Kafka polling to maximize single-core throughput for the orchestrator.
- **Batching**: Enforce batch sizes of 500-1000 for GNN relationship modeling and threat scoring.
- **Vectorization**: Utilize `numpy` and `torch` vectorized operations to avoid Python-level loops in the Fusion Service.

## 2. Memory & Streaming
- **Controlled Buffering**: Implement `asyncio.Queue(maxsize=10000)` to provide backpressure between the Ingest (Stage 2) and Fusion (Stage 4) layers.
- **TCMalloc**: Use `LD_PRELOAD=/usr/lib/libtcmalloc_minimal.so.4` in sidecar containers to reduce memory fragmentation under bursty loads.

## 3. Kafka Tuning
| Parameter | Value | Purpose |
| :--- | :--- | :--- |
| `num.partitions` | 32+ | Parallelism across consumer groups. |
| `batch.size` | 65536 | Maximize throughput per request. |
| `compression.type` | `zstd` | Balanced CPU/Compression ratio for tactical data. |
| `linger.ms` | 20 | Increase batching efficiency during burst. |

## 4. Kubernetes (Infrastructure)
- **HPA (Horizontal Pod Autoscaler)**:
  - Target: 70% CPU, 80% Memory.
  - Scale Factor: Up to 50 replicas for `fusion-service`.
- **Anti-Affinity**: Ensure `fusion-service` and `kafka-broker` pods are scheduled on different physical nodes to avoid I/O contention.

## 5. Model Inference (XAI & Prediction)
- **ONNX Quantization**: Convert GNN and LSTM models to `int8` for edge-deployable nodes.
- **TensorRT**: Utilize GPU acceleration for regionales fusion nodes (Stage 4).
- **Warm Cache**: Pre-load SHAP explainers in Stage 5 to avoid initialization latency.

## 6. Database (PostGIS & Neo4j)
- **Index Optimization**: Use GIST indexes for PostGIS `geometry` columns.
- **Partitioning**: Partition the `tracks` table by `timestamp` (daily) to maintain search performance in Stage 10.
