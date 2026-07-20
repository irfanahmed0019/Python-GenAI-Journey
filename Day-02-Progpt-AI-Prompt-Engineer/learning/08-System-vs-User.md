# System vs User

> Reference code:
```python
messages = [
    {"role": "system", "content": f"You are a tutor helping a {self.level} student."},
    {"role": "user", "content": question}
]
```

## 🤔 My Initial Thought

"`system` and `user` are just labels I can name anything — like calling one message `"intro"` and the other `"question"`. The AI probably just reads all the text together regardless of the label."

## ❌ Why My Thinking Was Wrong

These aren't arbitrary labels you invent — they're a fixed vocabulary defined by Mistral's (and virtually every major LLM provider's) API contract. The model is specifically trained to treat text tagged `"system"` very differently from text tagged `"user"`: the system role sets persistent behavior/persona instructions that should hold across the entire conversation, while the user role represents what the actual human is asking right now. If you swapped them, or invented a label like `"intro"`, the API would likely reject the request entirely, or the model would receive no special instruction-following signal at all — the words would just look like undifferentiated text.

## 📖 What is it?

`"role"` is a required key in each message dictionary sent to a chat-completion API, telling the model *who* is speaking. The three standard roles are `system` (instructions/persona set by the developer), `user` (the human's input), and `assistant` (the model's own prior replies, used to maintain conversation history). In our project, we only send `system` and `user`, since it's a single-turn question, not an ongoing multi-turn conversation.

## 🎯 Why Does It Exist?

Roles exist because a raw block of text alone can't distinguish "instructions you must always follow" from "the specific thing being asked right now." Without this separation, there would be no reliable way to make the model consistently behave as (for example) "a tutor helping a beginner student" across every single question — you'd have to re-explain that persona inline with every user question, and the model would have no structural signal that this part is a standing instruction versus a one-off request.

## ⚙️ Internal Working

1. Before training, models like Mistral's are fine-tuned on huge datasets of conversations explicitly formatted with role tags, teaching the model different statistical behavior depending on which role a piece of text is attached to.
2. When your Python `messages` list is serialized to JSON and sent to the API, the roles are preserved exactly as separate fields, not merged into a single string.
3. Internally, before the model does anything, the API server usually converts this list into a single formatted "prompt" text using special tokens the model was trained to recognize (this exact formatting is provider-specific and generally hidden from you) — something conceptually like inserting invisible markers around each role's content so the model's internal attention mechanism can differentiate them.
4. The model then generates its next tokens conditioned on this structure, giving heavier "weight" to system-role content as behavior-shaping instructions, distinguished from user-role content as the specific task.

## 🧠 Mental Model

Think of it like a phone call between three people wearing name tags: "Manager" (system), "Customer" (user), and "Employee" (assistant, the model itself). The model, playing the Employee, has been trained its whole life to always defer to whatever the Manager says about how to behave, while treating whatever the Customer says as the actual request to fulfill. Swap the name tags, and the entire social dynamic collapses — the model no longer knows who's giving instructions and who's asking questions.

## 🌍 Real World Analogy

A courtroom. The judge's instructions to the jury ("system": general standing rules for how to behave) are treated completely differently from a witness's testimony ("user": the specific content being addressed right now) — even though both are just spoken words in the same room, their *role* completely changes how they're supposed to be used.

## 🧩 Code Breakdown

```python
{"role": "system", "content": f"You are a tutor helping a {self.level} student."}
```
- `{ }` — a dictionary literal.
- `"role"` — a required key the API looks for to determine how to treat this message.
- `"system"` — the specific role value indicating this message is a standing behavioral instruction.
- `"content"` — the required key holding the actual text of the message.
- `f"You are a tutor helping a {self.level} student."` — an f-string; `{self.level}` is substituted at runtime with the current student's level (e.g. `"beginner"`), dynamically customizing the persona per student.

```python
{"role": "user", "content": question}
```
- `"role": "user"` — marks this message as coming from the human, the specific thing being asked right now.
- `"content": question` — the actual text of the question, taken directly from the local variable `question` with no modification.

## Memory Diagram

```
messages -> [
  { "role": "system", "content": "You are a tutor helping a beginner student." },
  { "role": "user",   "content": "What is a for loop?" }
]
```

Both dictionaries are separate objects sitting inside one list; the model receives them as distinct, tagged units — never concatenated into one plain string on your end.

## Execution Flow

1. Python evaluates the f-string, substituting the current `self.level` value, producing the system message's `content` string.
2. Both dictionaries are constructed and placed into a new list, bound to `messages`.
3. This list is passed as the `messages` argument to `client.chat.complete(...)`.
4. The SDK serializes this list into JSON, preserving the role/content structure exactly, and sends it to Mistral's servers.
5. Mistral's servers format this into whatever internal representation the model expects, generate a response conditioned on both roles, and return the result.

## Common Beginner Mistakes

- Putting persona/instruction text into the `user` message instead of `system`, then wondering why behavior isn't consistent across multiple questions.
- Inventing custom role names (like `"instructions"`) that the API doesn't recognize, causing errors or ignored content.
- Forgetting to include a `system` message at all, resulting in a generic, unguided response with no persona or constraints applied.

## My Mistakes

Your earlier question — "why does the API know who is the system and who is the user?" — hints at a subtlety worth internalizing: the API doesn't "know" this by magic or by parsing your text's meaning; it knows purely because *you* explicitly tagged each dictionary with the correct `"role"` key. The model's training is what makes it behave differently based on that tag, but the tagging itself is manual, done by you (or the SDK on your behalf), every single request.

## Key Takeaways

- `system`, `user`, and `assistant` are a fixed, standard vocabulary — not arbitrary labels you invent.
- `system` messages set persistent instructions/persona; `user` messages are the specific request.
- The model's differentiated behavior comes from training, not automatic text analysis of your specific message.

## Interview Questions

**Easy**
- Q: What are the three standard roles used in chat-completion messages?
  A: `system`, `user`, and `assistant`.

**Medium**
- Q: Why would putting persona instructions in the `user` message instead of `system` lead to inconsistent behavior across a conversation?
  A: The `system` role is specifically trained to be treated as a standing, persistent instruction that should shape behavior for the whole interaction. Content placed in `user` is treated as the specific request at hand, so instructions there are more likely to be treated as one-off context rather than an enduring behavioral rule, especially across multiple separate requests.

**Hard**
- Q: What happens if you omit the `system` message entirely from your `messages` list — does the model just refuse to respond?
  A: No, the model will still generate a response using only the `user` message, but it falls back to its default, general-purpose behavior with no custom persona or constraints applied — so instead of "a tutor helping a beginner student," you'd get whatever generic answering style the model defaults to.

**Expert**
- Q: How does an LLM's transformer architecture actually "know" to treat system-role content differently from user-role content, given both are ultimately just tokens fed into the same model?
  A: During fine-tuning (specifically instruction-tuning / RLHF-style training), the model is trained on enormous numbers of examples where special formatting tokens or markers wrap each role's content distinctly, and the desired outputs consistently reflect deference to system-role content over user-role content. Through this repeated training signal, the model's learned attention patterns and weights come to associate those specific structural markers with different statistical behavior — it isn't reasoning about "who's the boss" at inference time, it's pattern-matching against the deeply ingrained training distribution where system-tagged tokens reliably preceded a certain kind of compliant, persona-consistent output.
