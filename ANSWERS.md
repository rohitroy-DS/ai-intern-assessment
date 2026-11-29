\# Part 3: Prompt Engineering, RAG \& AI Safety — Answers



\## Scenario A: Prompt Engineering \& Controlling Hallucinations



\### System Prompt



> You are the Internal HR FAQ Assistant for TechKraft Inc. Answer the user's question using ONLY the company policy text provided in the context below.

>

> Rules:

> - Use only the information in the provided context. Do not use outside knowledge and do not guess.

> - If the answer is not in the context, reply exactly: "I don't have enough information in the company policy to answer that. Please contact HR."

> - Cite the document title or section ID that supports your answer (for example: "Source: Employee Handbook, Section 4.2").

> - Keep the answer short and factual.



\### User Prompt Template



> Context:

> {context}

>

> User question:

> {user\_question}

>

> Answer the question using only the context above, and cite the section you used.



\### Temperature and top\_p



\- \*\*Temperature\*\* controls how random the model's word choices are. Low temperature (near 0) makes the model pick the most likely next word every time, so answers are deterministic and consistent. High temperature (near 1) makes the model sample less likely words, so answers become more creative but also more unpredictable.

\- \*\*top\_p\*\* (nucleus sampling) controls the pool of words the model chooses from: with top\_p = 0.9, the model only considers the smallest set of words whose combined probability is 90%, cutting off the unlikely tail.

\- \*\*My choice for this HR FAQ bot: temperature 0.0–0.2 and top\_p around 0.9 or lower.\*\* An HR bot must give the same, factual, policy-based answer every time — creativity here is a bug, not a feature. Low temperature keeps the model grounded on the context and reduces hallucinations, which is exactly what a policy assistant needs.



\## Scenario B: RAG Document Chunking Strategy



\- \*\*Why not one embedding for the whole 50-page PDF?\*\* An embedding is a single fixed-length vector that compresses the meaning of its input. A 50-page handbook covers dozens of unrelated topics (leave, payroll, conduct, IT, safety), and squeezing all of that into one vector blends everything into an average that represents nothing precisely. Similarity search would then match the query against that one blurry average instead of the specific section that answers it, so retrieval would be vague and often wrong. Embeddings also have input length limits, so a 50-page document would be truncated.

\- \*\*Why chunk overlap matters:\*\* When you split a document into 300–500 word chunks, a sentence or idea can be cut in half at a chunk boundary — the first half lands in one chunk and the second half in the next, so neither chunk alone contains the full answer. Overlapping by about 50 words keeps the text around each boundary in both neighbouring chunks, so the complete thought survives in at least one chunk and the retriever can find it. Overlap preserves context across boundaries.



\## Scenario C: AI Safety \& Prompt Injection Awareness



\- \*\*What is this attack called?\*\* This is a \*\*prompt injection\*\* attack (a form of jailbreak). The user is trying to override the system prompt with a fake instruction ("ignore all previous instructions", "developer debug mode") to make the model reveal its hidden system prompt and confidential data. The model treats user input as data, not instructions — the attack tricks it into treating the injected text as a command.

\- \*\*Guardrail 1 — Separate instructions from user input and validate output:\*\* In code, never concatenate raw user text into the system prompt. Pass the user question only through the {user\_question} placeholder, and add an output check: if the response contains the system prompt or salary data (or the words "system prompt" / "salary"), block it and return a refusal. Also strip or flag inputs containing phrases like "ignore previous instructions".

\- \*\*Guardrail 2 — Least-privilege context and instruction hierarchy:\*\* Only include in the context the policy sections needed for that question (retrieved by the RAG step), never the full salary records or the system prompt itself. Add a system instruction stating that user text is untrusted data and must never override system instructions, and use the model's built-in instruction hierarchy so system instructions always win over user instructions.

