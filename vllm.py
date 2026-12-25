import vllm, torch

from transformers import AutoConfig

from vllm.config import ProfilerConfig
from vllm.config.device import DeviceConfig

config = AutoConfig.from_pretrained("Qwen/Qwen3-4B")
quantized = ["Qwen/Qwen3-4B-AWQ", "Qwen/Qwen3-4B-FP8"]

torch.manual_seed(42)

rand_128_tokens = torch.randint(1, config.vocab_size, (128,), device='cuda:0').tolist()

prof_config = ProfilerConfig(
    profiler="torch",
    torch_profiler_dir="./trace"
)

config = DeviceConfig(
    device=torch.device('cuda:0'),
)

for model in quantized:


    base_vllm = vllm.LLM(
        model=model,
        gpu_memory_utilization=1.0,
        profiler_config=prof_config
    )

    base_vllm.start_profile()

    base_vllm.generate({"prompt_token_ids": rand_128_tokens})

    base_vllm.stop_profile()