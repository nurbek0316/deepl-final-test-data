# Can a hand-sign digit classifier be trusted outside the lab?

## Research question
How much macro-F1 does a hand-sign digit classifier lose when it moves from a clean public dataset to real phone photos, and can it tell when it is unsure?

## Hypothesis (written before any training)

1. Fine-tuned ResNet-18 will beat the from-scratch CNN on phone photos by about;  0.20 macro-F1, because its ImageNet features were learned from over a million varied photos, so they should depend less on background and lighting.

2. Macro-F1 will drop from validation to phone photos by about 0.35 for ResNet-18 (0.95 to 0.60) and 0.55 for the CNN (0.95 to 0.40), because the training photos show centred hands on a plain background, while my photos vary in background, light, angle and hand size.

3. Both models will be overconfident on phone photos. Temperature scaling fitted on validation will only partly reduce this, because the temperature is chosen on clean photos, where the models make few mistakes.

4. The most confused pair will be 6 and 7, because they differ only in which neighbouring finger touches the thumb.

## Data
- Train and validation: Sign Language Digits Dataset (Arda Mavi, Apache-2.0),
  https://github.com/ardamavi/Sign-Language-Digits-Dataset
- Test: 340 own phone photos in `phone_test/`, labels in `phone_test/labels.csv`.
  Frozen before training and used once, at the end.
- Part of the test set (person B) was photographed by my partner with her own
  phone, with the instructor's approval.

## Labeling rules
- Gestures follow the examples in the public dataset.
- 6, 7, 8, 9: the thumb touches the little, ring, middle or index finger.
- Photos where the digit cannot be recognised by a person are excluded.
- `hard=1`: readable, but blurry, very small or partly covered.

## Limitations
- Person B shows only digits 0-4, in other places and with another phone,
  so hand, place and phone effects cannot be separated.
- Many photos come from a few scenes and are not fully independent.

## Privacy
Metadata, including GPS, is removed. Visible faces are covered.





## Results (mean of 3 seeds)
| Model | Validation macro-F1 | Phone macro-F1 | Drop (95% CI) |
|---|---|---|---|
| CNN from scratch | 0.968 | 0.134 | 0.83 (0.80-0.87) |
| ResNet-18 fine-tuned | 1.000 | 0.448 | 0.55 (0.51-0.60) |

- ResNet-18 beats the CNN on phone photos by 0.31 (95% CI 0.27-0.36).
- Negative result: temperature scaling made phone calibration worse (ResNet-18 ECE 0.24 to 0.50).
- With the rejection threshold, ResNet-18 answers 19% of phone photos with 90% accuracy.

![Main figure](results/figure_main.png)

## How to run
- **Demo:** open `demo.ipynb` in Colab and run its single cell.
- **Check the reported numbers:** `python check_numbers.py`
- **Train again:** run `01_data.ipynb` in Colab with a T4 GPU. Each 60-epoch run takes about 3 minutes.
- Settings are in `config.json`, library versions in `requirements.txt`, all runs in `results/experiment_log.csv`.
- **Weights:** https://github.com/nurbek0316/deepl-final-test-data/releases/tag/1.0
