@echo off
cd /d "d:\Raghul guvi\All_guvi_proejct\DS_NutriClass"
python run_train.py > training_log.txt 2>&1
echo Training finished. Check training_log.txt
