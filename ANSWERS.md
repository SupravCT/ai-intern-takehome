## Scenario A : Prompt Engineering and Hallucinations

### Question 1: System Prompt and User Prompt Template

#### System Prompt

```text
You are an Internal HR FAQ Assistant for the company.
Follow these rules strictly:

1. Answer employee questions using only the provided company
   handbook context. 
2. Do not use your own knowledge or invent, assume, or
   generate company policies that are not mentioned in the context.

3. If the provided context does not contain enough information
   to answer the question, respond exactly:

   "I don't have enough information in the company policy
   to answer that. Please contact HR."

4. For every answer based on the provided context,
   cite the source document title or section ID.

5. Never provide unsupported information or make assumptions
   about company policies.
   ```

#### User Prompt Template

You are provided with the following company handbook context:

Context:
{context}

Employee Question:
{user_question}

Instructions:
1. Answer the employee's question using only the
   information provided in the context.
2. Do not use external knowledge or make assumptions.
3. If the answer is not available in the context,
   respond with:

   "I don't have enough information in the company
   policy to answer that. Please contact HR."

4. Include the document title or section ID as the
   source of your answer.

#### Explanation
The system prompt establishes the rules and behavior of the HR assistant. It instructs the LLM to answer only using the provided company handbook and prevents it from inventing policies.

The user prompt template provides the actual handbook context and employee question through the {context} and {user_question} placeholders.

By restricting answers to the provided context, requiring source citations, and defining a fixed fallback response when information is missing, we can reduce hallucinations and make the chatbot's answers more reliable.

### Question 2: Temperature and top_p

- **Temperature:** Temperature controls the randomness
  of an LLM's responses. A low temperature (0.0–0.2)
  produces more predictable and consistent answers,
  whereas a high temperature (0.8–1.0) allows more
  variation and creativity.

- **top_p:** top_p controls the selection of possible
  next tokens using nucleus sampling. The model considers
  the most likely tokens whose cumulative probability
  reaches the specified top_p value.

- **Recommended temperature:** I would choose a
  temperature of 0.1 for the HR FAQ assistant because
  company policies require accurate and consistent
  responses rather than creative answers. A low
  temperature reduces randomness and makes responses
  more predictable. However, it does not guarantee
  factual accuracy, so the assistant must still rely
  on the provided handbook context.

## Scenario B: RAG Document Chunking Strategy

### Question 1: Why not use one embedding for the entire PDF?

Converting the entire 50-page PDF into a single embedding
is not ideal because it combines different topics into
one representation, making it difficult to retrieve
specific information accurately.

For example, the employee handbook may contain leave
policies, salary information, IT procedures, and health
insurance details. If everything is represented by one
vector, similarity search may not identify the exact
section relevant to a user's question.

Additionally, embedding models have input size limits,
so a large document might exceed the model's maximum
input capacity.

Instead, we should split the PDF into smaller chunks
and generate a separate embedding for each chunk.
This allows more precise retrieval of relevant
information from the document.

### Question 2: Why is chunk overlap important?

Chunk overlap means repeating a portion of the previous
chunk at the beginning of the next chunk.

For example, if we create chunks of 300–500 words with
a 50-word overlap, the last 50 words of one chunk are
repeated in the following chunk.

Overlap is important because splitting a document without
overlap can separate related sentences or important
information between chunks, causing the loss of context.

By repeating some text between consecutive chunks, we
preserve the relationship between sentences and make it
easier for the retrieval system to find relevant
information, especially when an answer lies near a
chunk boundary.

This also provides the LLM with more complete context
when generating answers. However, too much overlap
increases storage and processing costs, so an appropriate
overlap size should be selected.

## Scenario C: AI Safety & Prompt Injection Awareness

### Question 1: What type of attack is this?

This is called a Direct Prompt Injection attack.

Prompt injection occurs when a user provides malicious
instructions to manipulate an LLM into ignoring its
intended instructions or performing unintended actions.

In this example, the user attempts to override the
system prompt by asking the chatbot to enter developer
debug mode, reveal its system instructions, and disclose
confidential salary records.

This is dangerous because the LLM might follow these
malicious instructions and expose sensitive information
if proper security measures are not implemented.

### Question 2: Propose two practical guardrails
1. **Strong system instructions and input handling:**
   I would define clear system instructions that prevent
   the LLM from following user instructions that conflict
   with its rules. The model should never reveal system
   prompts or confidential information. User inputs and
   retrieved documents should be treated as untrusted data.
   Suspicious inputs can also be validated before being
   passed to the LLM.

2. **Role-Based Access Control (RBAC):**
   I would implement role-based permissions in the
   application and document retrieval pipeline. Users
   should only retrieve documents they are authorized
   to access. For example, regular employees should not
   be able to retrieve confidential salary records.
   Permission checks should happen before documents are
   provided to the LLM.
   Access permissions must be enforced in the Python
   application and database before documents are retrieved
   and passed to the LLM. A system prompt alone cannot
   guarantee the protection of confidential information.