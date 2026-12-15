import numpy as np
import pandas as pd
import torch
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from transformers import AutoModelForSequenceClassification, AutoTokenizer

MODEL_ID = "victoriavllso/fake-news-detector"
CSV_PATH = "avaliacao.csv"  # ajuste para o caminho e colunas do seu arquivo
TEXT_COL = "text"
LABEL_COL = "label"  # 0 = Real, 1 = Fake (confira o mapeamento do seu dataset)

device = "cuda" if torch.cuda.is_available() else "cpu"
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_ID).to(device)
model.eval()

df = pd.read_csv(CSV_PATH)
texts = df[TEXT_COL].astype(str).tolist()
y_true = df[LABEL_COL].astype(int).tolist()

y_pred, confidences = [], []
batch_size = 32

with torch.no_grad():
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        enc = tokenizer(batch, padding=True, truncation=True, max_length=512, return_tensors="pt").to(device)
        probs = torch.softmax(model(**enc).logits, dim=-1).cpu().numpy()
        preds = probs.argmax(axis=-1)
        confs = probs.max(axis=-1)
        y_pred.extend(preds.tolist())
        confidences.extend(confs.tolist())

print("Acurácia:", round(accuracy_score(y_true, y_pred), 4))
print("Matriz de confusão:\n", confusion_matrix(y_true, y_pred))
print("\nRelatório por classe:\n", classification_report(y_true, y_pred, digits=4))

df["pred"] = y_pred
df["confidence"] = confidences
erros = df[df["pred"] != df["label"]].sort_values("confidence", ascending=False)
print("Total de erros:", len(erros))
print(erros[[TEXT_COL, LABEL_COL, "pred", "confidence"]].head(10).to_string(index=False))