from transformers import pipeline

# Lighter & faster model than bart-large-mnli
classifier = pipeline("zero-shot-classification", model="valhalla/distilbart-mnli-12-1")
CANDIDATE_LABELS = ["invoice", "purchase order", "contract"]

def classify(text):
    if not text:
        return "unknown", 0.0
    # use only first 1000 chars
    result = classifier(text[:1000], candidate_labels=CANDIDATE_LABELS)
    label = result['labels'][0]
    score = float(result['scores'][0])
    return label, score
