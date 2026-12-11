# Lab Report — Chapter 12: K-Nearest Neighbors

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — the k comparison, the before/after normalization results, and your recommendation.*

```text
k comparison:
dog
cat
dog

Before/ after normalization results:

Before: standard
after: standard

recommendation:
4.6666666666667

```

## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**
   - *"You're similar to the people around you" is the whole idea.*

   K-nearest neighbors is a technique that makes predictions by identifying the K most similar observations and using their known characteristics to predict an unknown characteristic. It's based on the idea that similar observations are likely to have similar characteristics or outcomes.

2. **Two classmates pick k = 1 and k = 15 on the same data and get different answers. What is each one doing wrong, or right?**

   With k = 1, the prediction relies on a single neighbor, making it sensitive to noise and outliers. With k = 15, the prediction considers more observations but may include distant and less relevant neighbors. A suitable K value should balance sensitivity to individual observations and generalization

3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**

   A user's viewing history can be transformed into numerical features such as movie ratings, preferred genres, viewing frequency, and watch duration. These features form a vector that can be compared with other users' vectors to identify people with similar preferences and recommend movies they enjoyed.
