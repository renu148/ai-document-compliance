import os
'replacements': m.replacements,
'offset': m.offset,
'length': m.errorLength,
'context': m.context}
)
return {'count': len(matches), 'issues': issues}


def gpt_assess_and_rewrite(text: str, guidelines: str = "Follow standard English writing guidelines: clarity, grammar, concise sentences, active voice.") -> Dict[str, Any]:
# If OpenAI is available, use it for richer analysis and rewrite
if openai:
prompt = (
f"You are an expert English editor.\nGuidelines:\n{guidelines}\n\n"\
f"1) Summarize main compliance problems (grammar, clarity, structure).\n2) Provide bullet list of issues with examples.\n3) Provide a corrected/re-written version of the text (only if length < 2000 chars).\n\nText:\n" + text
)
resp = openai.ChatCompletion.create(
model="gpt-4o-mini", # placeholder, change to available model
messages=[{"role": "user", "content": prompt}],
temperature=0.0,
max_tokens=1200,
)
content = resp['choices'][0]['message']['content']
return {'analysis': content}
else:
# Fallback: return rule-based report only
return {'analysis': 'OpenAI unavailable — returning rule-based report', 'rule_report': rule_based_report(text)}


def rewrite_with_gpt(text: str, guidelines: str) -> str:
if openai:
prompt = f"Rewrite the following text to comply with these guidelines:\n{guidelines}\n\nText:\n{text}\n\nReturn the rewritten text only."
resp = openai.ChatCompletion.create(
model="gpt-4o-mini",
messages=[{"role": "user", "content": prompt}],
temperature=0.0,
max_tokens=1500,
)
return resp['choices'][0]['message']['content']
else:
# No-op fallback
return text
