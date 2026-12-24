import vllm, torch

from transformers import AutoConfig, BitsAndBytesConfig

from vllm.config import ProfilerConfig

config = AutoConfig.from_pretrained("Qwen/Qwen3-4B")

quantize_config = BitsAndBytesConfig(
    load_in_4bit=True,
)

torch.manual_seed(42)

rand_128_tokens = torch.randint(1, config.vocab_size, (128,), device='cuda').tolist()

prof_config = ProfilerConfig(
    profiler="torch",
    torch_profiler_dir="./traces"
)

base_vllm = vllm.LLM(
    "Qwen/Qwen3-4B",
    quantization="bitsandbytes",
    dtype="auto",
    gpu_memory_utilization=0.9,
    profiler_config=prof_config
)

base_vllm.start_profile()

base_vllm.generate({"prompt_token_ids": rand_128_tokens})

base_vllm.stop_profile()