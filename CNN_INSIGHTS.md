# Insights regarding Uploaded Image Classification:
1. All three models has the same correct classification of the golden retriever for Dog_01

2. While **VGG** and **ResNet** correctly classified the flipped image, **AlexNet** fell short and wrongly classified it as _cocker spaniel, english cocker spaniel, cocker_

3. **AlexNet** again did not classify it correctly, but still identified it as a fox, not a dog and it identified the mug as a cup, which is similar enough.&nbsp;The other 2 models correctly identified the coffee mug, but did not get the animal correct, **ResNet** identified it as a brush kangaroo, **VGG** identified it as a sorrel(most likely a sorrel horse)

4. I think **ResNet** had the best performance for the uploaded images, although the brush kangaroo identification was not accurate, the general color distribution made it a better guess than the sorrel.