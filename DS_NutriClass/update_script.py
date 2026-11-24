# Update script for real data  
c = open(r'd:\Raghul guvi\All_guvi_proejct\DS_NutriClass\train_real_data.py', 'r', encoding='utf-8').read()  
c = c.replace("'food_name'", "'Food_Name'")  
c = c.replace("'synthetic_food_dataset_imbalanced.csv'", r"'..\\NutriClass-Food-Classification-Using-Nutritional-Data\\data\\raw\\food_nutrition_100x_live (1).csv'")  
FEAT_OLD = "['calories','protein_g','carbs_g','fat_g','fiber_g','sugar_g','sodium_mg','vitamin_c_mg']"  
FEAT_NEW = "['Calories', 'Protein', 'Fat', 'Carbs', 'Sugar', 'Fiber', 'Sodium', 'Cholesterol', 'Glycemic_Index', 'Water_Content', 'Serving_Size']"  
c = c.replace(FEAT_OLD, FEAT_NEW)  
open(r'd:\Raghul guvi\All_guvi_proejct\DS_NutriClass\train_real_data.py', 'w', encoding='utf-8').write(c)  
print('Updated successfully') 
