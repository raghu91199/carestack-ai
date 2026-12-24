Q1) What happens when my script calls the model?
Ans. Script calling the models does the following things:
	1. Script sends and HTTP POST request to Ollama's local server with the model name and prompt.
	2. Ollama loads the model's weight into RAM if they aren't there already. That's why first call is slow.
	3. The prompt is split into tokens and processed in one go.
	4. The model then generates the answer (one token at a time). Each new token depends on all the previous ones, so it can't be done in parallel.
	5. Generation stops at the end of text token or a length limit, and Ollama returns JSON with the text plus stats.

Q2) What does "stream": False change?
Ans. With "stream": False, Ollama finishes the computing first and then sends response in one go. 
     With "stream": True, Ollama sends the answer in pieces as it's generated, a small JSON chunk per token or few tokens. That's the "typing" effect we see in ChatGPT.
     Total time is the same either way. Streaming only changes how soon the user sees the first words, which matters on slow hardware.

Q3) Why was tinyllama about 4x faster than phi3?
Ans. Generation on CPU is limited by how fast weights can be read from RAM. phi3's file is about 3.5x bigger than tinyllama's, and it ran about 3.8x slower. The tradeoff is quality.