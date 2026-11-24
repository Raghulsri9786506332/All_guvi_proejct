import os  
ROOT = r"d:\Raghul guvi\All_guvi_proejct\DS_NutriClass"  
  
# Fix predictor.py  
predictor_path = os.path.join(ROOT, 'src', 'predictor.py')  
with open(predictor_path, 'r', encoding='utf-8') as f:  
    content = f.read()  
content = content.replace("model_dir: str = 'models'", "model_dir: str = r'd:\Raghul guvi\All_guvi_proejct\DS_NutriClass\models'")  
with open(predictor_path, 'w', encoding='utf-8') as f:  
    f.write(content)  
print('Fixed!') 
