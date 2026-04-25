from sklearn.metrics import f1_score
from rouge_score import rouge_scorer

y_true = ["toxic", "safe", "toxic", "safe"]
y_pred = ["toxic", "safe", "safe", "safe"]

print("F1 Score:", f1_score(y_true, y_pred, average="macro"))

scorer = rouge_scorer.RougeScorer(['rougeL'], use_stemmer=True)
score = scorer.score("AI is useful", "AI is helpful")

print("ROUGE-L:", score["rougeL"].fmeasure)