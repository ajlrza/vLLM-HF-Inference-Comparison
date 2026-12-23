import transformers, vllm

import matplotlib as plt
import pandas as pd

from transformers import AutoTokenizer, AutoModelForCausalLM

tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B")
model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B", device_map="auto")
messages = [
    {"role": "user", "content": "Hello World!"},
]
inputs = tokenizer.apply_chat_template(
	messages,
	add_generation_prompt=True,
	tokenize=True,
	return_dict=True,
	return_tensors="pt",
).to(model.device)

# ------------------------------------------------------------

with torch.profiler.profile(
    activities=[torch.profiler.ProfilerActivity.CUDA],
    with_flops=True,
    execution_trace_observer=(
        ExecutionTraceObserver().register_callback("./execution_trace.json")
    ),
) as prof:
    outputs = model.generate(**inputs, max_new_tokens=256)
    print(tokenizer.decode(outputs[0][inputs["input_ids"].shape[-1]:]))

avg_tfr_events = prof.key_average()

# ------------------------------------------------------------

base_vllm = vllm.LLM("Qwen/Qwen2.5-0.5B")

with torch.profiler.profile(
    activities=[torch.profiler.ProfilerActivity.CUDA],
    with_flops=True,
    execution_trace_observer=(
        ExecutionTraceObserver().register_callback("./execution_trace.json")
    ),
) as prof:
    base_vllm.generate("Hello World!")
    

avg_vllm_events = prof.key_averages()

# ------------------------------------------------------------

import pandas as pd

vllm_df = pd.DataFrame([
    {
        "name": e.key,
        "count": e.count,
        "flops": e.flops,
        "device_time_total_us": e.device_time_total,        
        "self_device_time_total_us": e.self_device_time_total,
        "device_time_avg_us": e.device_time,
        "device_memory_usage_bytes": e.device_memory_usage,
        "self_device_memory_usage_bytes": e.self_device_memory_usage,
        "input_shapes": str(e.input_shapes) if e.input_shapes else None,
    }
    for e in avg_vllm_events
])

vllm_df.to_csv('./vllm_raw_stats.csv')

tfr_df = pd.DataFrame([
    {
        "name": e.key,
        "count": e.count,
        "flops": e.flops,
        "device_time_total_us": e.device_time_total,        
        "self_device_time_total_us": e.self_device_time_total,
        "device_time_avg_us": e.device_time,
        "device_memory_usage_bytes": e.device_memory_usage,
        "self_device_memory_usage_bytes": e.self_device_memory_usage,
        "input_shapes": str(e.input_shapes) if e.input_shapes else None,        
    }
    for e in avg_tfr_events
])

tfr_df.to_csv('./trf_raw_stats.csv')

# ------------------------------------------------------------

SORT_PARAMS = (
    "flops", 
    "device_time_total_us", 
    "self_device_time_total_us", 
    "self_device_memory_usage_bytes"
)

for param in SORT_PARAMS:
    for generator in ('vllm', 'trf'):
        df = None
        if genreator == 'vllm':
            df = vllm_df.sort_values(param, ascending=False)
        else:
            df = trf_df.sort_values(param, ascending=False)
        df.to_csv(f'./{generator}_{param}.csv')

def plot_stat(param: str, generator: str) -> None:
    pass
