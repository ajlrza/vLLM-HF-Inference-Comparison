import torch

from transformers import AutoConfig, AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig

MODEL = "Qwen/Qwen3-4B"

config = AutoConfig.from_pretrained(MODEL)

quantize_config = BitsAndBytesConfig(
    load_in_4bit=True,
)
torch.cuda.set_per_process_memory_fraction(0.9, device=0)
torch.manual_seed(42)

rand_128_tokens = torch.randint(1, config.vocab_size, (1,128), device='cuda')

tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen3-4B")
model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-4B", quantization_config=quantize_config, device_map="auto")

with torch.profiler.profile(
    activities=[torch.profiler.ProfilerActivity.CUDA],
) as prof:
    model.generate(rand_128_tokens)

prof.export_chrome_trace("./trace.json")