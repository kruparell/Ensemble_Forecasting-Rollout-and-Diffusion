#!/bin/bash

#SBATCH --job-name=GloFAS_Temporal
#SBATCH --output=/home/mokr/Loss_Functions_Paper/ML_Training/Output_Files/GloFAS_Temporal.out
#SBATCH --error=/home/mokr/Loss_Functions_Paper/ML_Training/Output_Files/GloFAS_Temporal.out
#SBATCH --qos=nf
#SBATCH --mem-per-cpu=62Gb
#SBATCH --time=42:00:00

module load python3
module load ecmwf-toolbox
# python3 /home/mokr/Loss_Functions_Paper/ML_Training/GloFAS_Temporal_Properties.py
python3 /home/mokr/Loss_Functions_Paper/ML_Training/EFAS_Obs_Temporal.py