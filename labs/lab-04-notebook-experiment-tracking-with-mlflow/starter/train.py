import json
from pathlib import Path
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
X,y=load_breast_cancer(return_X_y=True)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000,C=.1))
model.fit(Xtr,ytr); pred=model.predict(Xte)
metrics={'accuracy':accuracy_score(yte,pred),'recall':recall_score(yte,pred),'f1':f1_score(yte,pred)}
Path('evidence').mkdir(exist_ok=True); Path('evidence/metrics.json').write_text(json.dumps(metrics,indent=2))
print(metrics)
