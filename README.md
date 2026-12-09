# Do Fed speeches move US bond yields?

AI for Finance (Prof. Josep Gisbert), Master in Finance, IE Business School. Kilian Eickermann.

Three families of machine learning methods taught in the course (supervised: logistic regression; unsupervised: k-means; neural: a multilayer perceptron) read the tone of Federal Reserve speeches, sentence by sentence. The project asks which method reads the tone best, and whether that tone lines up with, and can be traded on, the 2-year US Treasury yield once timing and costs are treated honestly.

## How to run

1. Open `Fed_Speeches_Capstone.ipynb` in Google Colab (File, Open notebook, GitHub, paste the address of this repository), or clone the repository and open it locally. All data are read from the `data/` folder; a local copy is used automatically when present.
2. Runtime, Run all. With the default `RETRAIN = False` the notebook reads the saved model results from `results/` and runs in a few minutes.
3. **Full retraining:** set `RETRAIN = True` in the setup cell and run all. Every model of Part 3 (TF-IDF, logistic regression, k-means, neural network, 16 walk-forward folds) is then refitted from scratch, which takes about 28 minutes on a laptop CPU, and `results/` is rewritten. The files in `results/` are the exact output of such a full run.

Dependencies are listed in `requirements.txt`. Tested from a clean start with Python 3.13, scikit-learn 1.9, statsmodels 0.15 and TensorFlow 2.22, under both pandas 3.0 and pandas 2.2 (identical results); Colab's preinstalled versions work. Part 4 ends with automated checks that stop the notebook if a chronology, timing or interpretation rule is broken.

## Repository

| Path | Content |
|---|---|
| `Fed_Speeches_Capstone.ipynb` | the whole analysis, with outputs |
| `data/fed_speeches_1996_2023.csv.xz` | the 5,355 US speeches of 1996 to 2023 from the CBS dataset, columns unchanged |
| `data/make_speech_extract.py` | how that file was cut from the full CBS file (183 MB, too large for GitHub) |
| `data/DGS2.csv`, `data/DGS10.csv`, `data/VIXCLS.csv` | FRED series, as downloaded |
| `data/master_mm_final_Oct_2024.xlsx` | FOMC meeting and minutes dates (Shah et al.), as downloaded |
| `data/lab-manual-combine-train-5768.xlsx`, `data/lab-manual-combine-test-5768.xlsx` | 2,379 labelled Fed sentences (Shah et al.), as downloaded |
| `results/` | saved predictions of every model in every walk-forward fold (output of the full run, read when `RETRAIN = False`) |
| `requirements.txt` | Python packages used |
| `outputs/speech_days.csv` | the cleaned speech-day dataset written by the notebook (one row per trading day with Fed speeches, 1996 to 2023) |
| `outputs/row_counts.csv` | rows kept at each cleaning step |

## Data sources and licences

- **Speeches:** Campiglio, E., Deyris, J., Romelli, D. and Scalisi, G. (2025), Warning words in a warming world: Central bank communication and climate change, *European Economic Review*, 178, 105101; dataset at cbspeeches.com. Free of charge for academic research and personal non-commercial use. Used here for coursework only.
- **Yields and VIX:** Federal Reserve Bank of St. Louis, FRED: DGS2, DGS10, VIXCLS.
- **Labelled sentences and FOMC dates:** Shah, A., Paturi, S. and Chava, S. (2023), *Trillion Dollar Words: A New Financial Dataset, Task and Market Analysis*, ACL 2023; github.com/gtfintechlab/fomc-hawkish-dovish, licence CC BY-NC 4.0.
- **Unscheduled Fed actions:** Federal Reserve press releases (nine dates, typed into the notebook).
- **Word-list benchmark:** Gorodnichenko, Y., Pham, T. and Talavera, O. (2023), The voice of monetary policy, *American Economic Review*, 113(2), 548-584, as coded by Shah et al.

## Use of generative AI

Generative AI tools (Claude, Anthropic) were used to assist with the coding, structuring, formatting and presentation of this project, including the organisation and transfer of results into the report and the presentation. All calculations, figures and substantive analysis were independently prepared and verified by me.
