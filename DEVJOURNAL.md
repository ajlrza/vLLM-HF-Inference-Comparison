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
myself, I would consider such engineering as optimization. In short, this project builds up my background and exposure to performance analysis, reading tracer files, and understanding how GPU architecture, operations. It also strengthens my capability of using vLLM, Transformers, and PyTorch as frameworks and toolings.

### ```Context```: **Framework Ignorance** - 10PM

####  ```Observation```

While I'm trying to test per code cell before running the entire script, the vLLM profile script finally ran until I came across an error indicating
an invalid operation involving "<" against token IDs. As it turns out, the random tokens, which I decided to swap to from using "Hello World" as a prompt,
were 2-Dimensional, such that the "<" operator could not work on an instance of list and int, which meant a list[int] or list of integers. This list of integers
came from the random tensors int. So I changed the dimensions to 1D only, which finally ran. Once it ran, I tried checking the trace json file and saw minimal
data involving the inferencing. As it turns out again, vLLM separated its internal generation therefore the torch profiler could not probe into it.

#### ```Action```

Use vLLM's native profiler config and prioritize vLLM profiling activity for now before HuggingFace

#### ```Takeaway```
Perhaps, before anything else reading the documentation and familiarizing myself with the framework and its architecture is better than
diving on to the script. It has costed me valuable time trying to address what is wrong with the script. From now on, I believe theory
is everything before implementing. Otherwise, you could unnecessarily reinvent the wheel or worst hit a roadblock like I did.


## [12/24/2026 / Entry #2] 

### ```Context```: **Change of Model & Overall Objeactive** - 3PM

####  ```Observation```

Yesterday. I had decided to use the same configs for both vLLM and HuggingFace along with manual seeding of 42 to ensure reproducibility and consistency. Part of that configuration is the quantized format for loading the model weights. I had an initial assumption that fp8 config for vLLM.LLM() would be equivalent to BitsAndBytes's load_in_8bit but I was unfortunately mistkaen. So I decided to direct all GPU workflow under Device 0 per vLLM and HF scripts, since I still do not know how to distribute
workload across devices and may vary across vLLM and HF due to their archietctures or that they handle the multi-GPU workload differently. Then, I hit another roadblock
where I ran out of memory in the vLLM side.

#### ```Action```

Change Qwen model to a quantized format instead due to 1. Quantization differences and 2. Device mapping & workload handling difference. The reason is that, quantized models were necessary for GPU T4 and since mapping to device 0 provides singular workload rather than letting vLLM and HF map to devices automatically, where the two of them handle it differently

#### ```Takeaway```

Research and research first beforehand, abstractions are different but fundamentals aren't, e.g quantization & tensors. Although, I have learned how to design and manage a project involving different systems and frameworks.

### ```Context```: **Further Pivot & Dropping HuggingFace Profiling** - 8PM

####  ```Observation```

After switching to GGUF, I have faced another bug again in vLLM, wherein the model weights were initialized immediately before waiting on a process - the core essence of what I understood from reading the issue on vLLM's repository. I did learn a bit technically and I went on to their codebase to see for myself. I could only grasp a bit, since I knew for a fact that it's not yet debugged. So I decided to drop GGUF, and move on again. I asked AI any other quantized file path that is under vLLM's registry
or ones that are able to be resolved. So, I landed with AWQ, it worked for the first time but only for vLLM. For HF, it did not work. I have forgotten the error since I already deleted the notebook to clutter up my space, it was a deliberate project choice. 

#### ```Action```

Focus on vLLM inference profile instead on Qwen3-4B-AWQ & Qwem3-4B-FP8. which is still under the profiling of quantized models.

#### ```Takeaway```

Along the way, one will experience a lot of bugs and errors if they choose not to ask AI, but at the same time it also prevents from leading me astray. I did not
ask AI to debug it fully, since I know it'll steer me in a different direction and that I hold the context itself. I also learned a bit of bug workflows in open-source
repository and reproducing them.

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------

#### ```OVERALL TAKEAWAY```

For years now, I saw more value in being able to develop brilliant personal projects where you engineer the logic, design the architecture, and implement them in code,
but perhaps the true value in industry lies in navigating code that people did not write and just being smart overall with using the tools/library/frameworks they've created. Although, I still place value in coding and software engineering, it's just that operating in silo may not be ideal. To be fair, I was able to build a mental model for this entire project, albeit it was just scripting and using other people's code. I'm able to read the documentation and whether or not to implement them in my script, and how they would affect it. Lastly, I think preparing ahead of time and having defined expectations, knowing what you must know and what to know, and scoped objectives is great rather than starting from top to bottom, because of this I went through a lot of iterations and took me 2 days just to complete a project that would only take less than or few hours for the average people.
