# deep-learning-final-test-data



\## Hypothesis (written before any training)

1\. Fine-tuned ResNet-18 will beat the from-scratch CNN on phone photos by about

&#x20;  0.20 macro-F1, because its ImageNet features were learned from over a million

&#x20;  varied photos, so they should depend less on background and lighting.

2\. Macro-F1 will drop from validation to phone photos by about 0.35 for

&#x20;  ResNet-18 (0.95 to 0.60) and 0.55 for the CNN (0.95 to 0.40), because the

&#x20;  training photos show centred hands on a plain background, while my photos

&#x20;  vary in background, light, angle and hand size.

3\. Both models will be overconfident on phone photos. Temperature scaling

&#x20;  fitted on validation will only partly reduce this, because the temperature is

&#x20;  chosen on clean photos, where the models make few mistakes.

4\. The most confused pair will be 6 and 7, because they differ only in which

&#x20;  neighbouring finger touches the thumb.

