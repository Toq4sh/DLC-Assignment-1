# Network intrusion detection across capture days

**Deep Learning in Cybersecurity · Assignment 1 · Astana IT University**

**[Read the full report (PDF, 16 pages)](DLC_Assignment1_Detailed_Report.pdf)** · [Download PDF](https://raw.githubusercontent.com/Toq4sh/DLC-Assignment-1/main/DLC_Assignment1_Detailed_Report.pdf)

[Open the executed notebook](Assignment1_DLC.ipynb) · [Download the HTML report](https://raw.githubusercontent.com/Toq4sh/DLC-Assignment-1/main/DLC_Report.html) · [Reproduce the analysis](#reproduce-the-analysis)

Can a model trained through Wednesday detect Friday's attacks? Logistic regression reached **0.8924 average precision** on the Friday sample, yet missed every attack in the high-rate subset at its Thursday cutoff.

![Precision and recall on Thursday and Friday](figures/precision-recall.png)

## Friday results

| Model | Average precision | Precision | Recall | False positive rate | CPU ms per 1,000 flows |
|:--|--:|--:|--:|--:|--:|
| Logistic regression | **0.8924** | 79.85% | 74.83% | 6.70% | 0.116 |
| Gradient boosting | 0.7146 | 76.79% | 59.28% | **6.36%** | 2.442 |
| Residual MLP | 0.8612 ± 0.0581 | 76.84% | 68.29% | 7.24% | 0.558 |

The MLP row averages three seeds (42, 1024, 2026). Its recall ranged from 43.24% to 88.88%. Timings exclude preprocessing.

## Experiment design

The bundled sample contains 150,000 flows from eight capture files. After filtering and sampling, the models use 66 features and 100,000 flows. Monday through Wednesday supply 70,000 training examples. Thursday and Friday supply 15,000 each for validation and testing. Training data alone determines the imputation and scaling parameters. Each model uses the threshold that maximizes attack F1 on Thursday.

![Attack share and family counts](figures/split.png)

The splits share no days, files or input hashes. Session IDs are unavailable. Removing ports and repeated inputs reduces the representation of repeated scans.

## High-rate traffic

Above the training 90th percentile of packet rate, 107 of 126 attacks were PortScan. Both classical models missed all 126. Only one MLP run detected any, with 50% recall and a 31.2% false positive rate. Traffic speed and attack composition both changed.

![Changes in AP, recall and false positive rate](figures/stress.png)

[Learning curves](figures/training.png) · [Confusion matrices](figures/confusion.png)

## Getting started

Open Assignment1_DLC.ipynb in JupyterLab to see the saved results. The included flows.csv.gz is read directly, so keep it compressed in the same folder.

## Reproduce the analysis

Use Python 3.13. From this folder in a terminal on macOS or Linux, run

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter lab Assignment1_DLC.ipynb
```

Select Restart Kernel and Run All Cells. No network access is needed for the experiment after installation. Timings depend on hardware. The narrative describes the saved reference run.

## Optional data rebuild

Download the eight .csv.parquet files from the [pinned machine_learning directory](https://huggingface.co/datasets/bvsam/cic-ids-2017/tree/70bac6246d99cf046186a02e1cce6883e2ffe7ea/machine_learning) to a separate directory. To regenerate the CSV in this folder, run `python prepare.py /path/to/machine_learning`. This replaces the bundled CSV. A different gzip implementation can change the file checksum.

The original dataset is [CIC-IDS2017, Canadian Institute for Cybersecurity](https://www.unb.ca/cic/datasets/ids-2017.html). See the notebook for attribution, sampling and AI disclosure.

## Attribution

I. Sharafaldin, A. H. Lashkari and A. A. Ghorbani (2018). *Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization*. ICISSP, Portugal.

OpenAI Codex assisted with implementation, execution, analysis and documentation. The notebook records the experimental decisions and limitations.
