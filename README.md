# TTS Model Quantization

## Overview
Techniques for quantizing Text-to-Speech (TTS) and speech models to 4-bit precision for efficient inference on limited hardware.

## Contents

| File | Description |
|------|-------------|
| `model_quantization_4bit.ipynb` | 4-bit quantization using bitsandbytes for TTS model compression |
| `parler_tts_streaming.ipynb` | Parler TTS streaming with quantized models |

## Purpose

Optimize TTS models for:
- Running large TTS models on consumer GPUs
- Reducing memory footprint
- Faster inference for real-time generation
- Deploying on edge devices or limited hardware
- Streaming audio generation

## Techniques Used

- **4-bit quantization**: Using bitsandbytes for NF4 quantization
- **LoRA integration**: Low-rank adaptation for fine-tuning quantized models
- **Streaming inference**: Optimized inference for real-time audio generation
- **Model compression**: Reduce model size while maintaining quality

## Models Target

- Parler TTS
- Speech T5
- Other transformer-based TTS models

## Requirements

- bitsandbytes
- accelerate
- transformers>=4.46.1
- torch>=2.3

## Quick Start

```python
from transformers import AutoModelForCausalLM, BitsAndBytesConfig
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype="float16",
)
model = AutoModelForCausalLM.from_pretrained("tts_model_name", quantization_config=bnb_config)
```

## Use Cases

- Real-time TTS on limited hardware
- Mobile TTS applications
- Batch processing with lower memory
- Production deployment optimization
