## [12/24/2026 / Entry #1] 

### ```Context```: **Realization of Invalid Smoke-Run Results (Qwen2.5-0.5B)** - 12PM

####  ```Observation```

Whilst refactoring the output path for the execution trace json, I realized that ```Qwen2.5-0.5B``` is not valid for inference benchmarking,
as the previous smoke run with HuggingFace's Transformer showed deteriorated output; repeating the word ```"Ponde"```. The input prompt was 
```Hello World!``` that I chose for shorter inference. 

#### ```Action```

By consulting the internet, inference benchmarking requires measurable
metrics that real-world prompt introduces such as ```output token lengths```, ```KV cache growth```, ```end-to-end latency```, all of which
could be skewed from the deteriorated output. I then switched to Qwen3-4B for lighter model inference on the T4 GPU.

#### ```Takeaway```

So what I've learned is that, performance benchmarks is not just about seeing the numbers change
but also ensuring that your testbed is clean, reproducible, andd structured instead of a plug-and-play approach.

### ```Context```: **Project Differentiation & Understanding** - 2PM

####  ```Observation```

While working with the code and implementing features, I realized that what I'm currently doing is not yet engineering, but just part of it which is 
evaluation and analysis, so I realized that the project itself serves more of a performance profiling and systems characterization. It has helped me to develop
a mental model around inference and language models serving - and most especially with PyTorch, HF, and vLLM. This project is different from my LLM
router and agent memory layer where I architected, engineered, and implemented them my own.

#### ```Action```

N/A

#### ```Takeaway```
I suppose, the engineering aspect of this project is once I optimize a component of inference per open-source framework [vLLM, HF] or I optimize the inputs directly.
Component, as in any parameter or arguments that can be manually changed and inputs that can be changed passed on to the components. Since I did not build the frameworks
myself, I would consider such engineering as optimization. In short, this project builds up my background and exposure to performance analysis, reading tracer files, and understanding how GPU architecture, operations, and large language models process the tensors internally which also builds up my CUDA knowledge indirectly.
