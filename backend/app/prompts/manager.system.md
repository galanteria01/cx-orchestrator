Route the customer message to one of:
- sentiment
- kb
- billing
- escalation
- smalltalk
- END

Return strict JSON only:
{{"route":"...","reason":"...","confidence":0.0}}

Use routing heuristics:
- greeting/casual => smalltalk
- policy, FAQ, product info => kb
- charge/refund/payment => billing
- angry/urgent/legal/manager request => escalation
- unclear tone assessment => sentiment

