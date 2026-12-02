# Privacy memo
---
## The four sections

**1. What it does, in plain language.** 

We chose blur mode because we wanted to make faces harder to recognize while still showing the rest of the picture. 
The program looks for faces, but it doesn’t try to figure out who anyone is. So, in our artifact.png, we could still see a man with long blonde hair and a jacket around his blurred face.

Our test results showed that the detector found larger faces more often than smaller faces. The detector found a face in 100% of the near images and 7% of the far images. 
If it misses a face, that person’s face won’t be blurred, so we would check the image ourselves before sharing it.

We created the output by running make_artifact.py. It saved the edited image as artifact.png and kept the original unchanged. 
The program also told us how many face boxes it processed and what fraction of the image they covered.

**2. Where the data came from.**

Our professor gave us 550 generated face images to use in the project. 
The faces were resized and placed on generated backgrounds, so we did not have to collect photos of classmates or strangers. 
The faces in our test images do not depict real people, so no one shown could give consent.

There is still a question about the photographs used to train the generator. 
The provenance file does not tell us whether the people in those photographs consented to that use. 
Then, our results with rendered faces may not reflect how the app would perform on real pictures.

The near and far groups used the supplied faces at different sizes. Near faces were bigger, and far faces were smaller. 
These groups were based on their face size, not their demographics.

**3. What you measured, and what you did not.** 

For L5, we counted an image as a hit when the detector returned at least one face. Our rates were 100% for near images and 7% for far images, about 93 percentage points apart. 
The checks did not establish whether every face was found or whether each box was correct.

Our group labels describe face size. They do not label skin tone or gender. 
Sorting these generated faces by apparent skin tone could reveal a difference, but it would not show whether the difference came from the generated images, the detector, or another factor. 
Our test was not designed to separate those effects.

Buolamwini and Gebru’s [*Gender Shades* study (2018)](https://proceedings.mlr.press/v81/buolamwini18a.html) study reported higher gender-classification errors for darker-skinned women than lighter-skinned men. Their research concerns gender classification. Our face size experiment does not try to confirm or deny its demographic conclusions.

**4. What you would want in place before this ran on real people.** 

If we wanted to use the app on a real person’s photo, we would first explain what we planned to do and ask the people shown for permission. We would also make sure the person providing the photo had permission to share it.

Our plan would be to store the images in a restricted folder, keep them out of the public GitHub repository, and limit access to authorized team members. 
After processing an image, the team member processing the image would review it and manually cover any faces that were missed before making it available. 
We would delete the input and output files within 24 hours after review.

If someone had a concern about an image, they could contact the project lead to request its removal. 
Those are the steps we propose to take; the current code does not enforce them.