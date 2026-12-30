# Which support requests should a person check?

Ahmadreza Samadi · 30 December 2026 · Local analysis plan written before computing the new comparisons

The published English BANKING77 split is familiar from earlier work. I know that the word model misses 619 of 3,080 test labels, the word-and-pair model misses 634, and the 308 smallest word score gaps include 206 misses. In a separate constructed binary scorecard I selected two examples where changing the second system changed both the review workload and the errors shared with the first. I have not counted the agreements on this benchmark yet. This plan has no external registration.

## Primary test

Keep the word classifier as the decision maker. A second classifier using words and adjacent word pairs can flag any request on which the category predictions differ. Use exactly that number of checks on the requests with the smallest first-model score gaps as a comparison. Count first-model mismatches against the supplied labels inside and outside each queue, distinct mismatches caught only by each policy, and the different requests selected. The primary contrast is the number of label mismatches left outside the queue of disagreements minus the number left outside the equal-sized queue of small gaps. Report either direction or a tie. Give the range for alternative choices at the boundary gap.

## Additional comparisons

Repeat with character trigrams as the second classifier. Does the partner with more label matches leave fewer same-category mistakes with the fixed word model? Report the same details for all six ordered choices of two classifiers to show dependence on the first classifier. Separate disagreements where both labels are wrong from those where exactly one is wrong. Report all 77 reference categories for the primary test. Recheck the primary result after excluding normalized sequences present in training and keeping only the first test row for each remaining sequence.

Use every training row, equal category priors, unit smoothing, repeated feature counts and no threshold tuning. Lowercase English letters and digits form tokens under the expression [a-z0-9]+. Pair features are adjacent token pairs added to the single words. For the character model join tokens with a single space, pad with one space on each side, and use every consecutive three-character slice, including spaces, with no word features. Ignore features unseen in training. Round log scores and gaps between the best two scores to ten decimals. Break category ties alphabetically and order gap ties by the SHA-256 digest of audit: followed by the one-based test row number in decimal, as in the earlier sampling exercise.

## Scope

One label per request. Human review is a referral only. The comparison assumes equal numbers of checks in a completed batch, without assuming equal time, computing cost, severity or a successful human correction. Do not equate a reference mismatch with a proven business mistake. Keep the question text out of the report. Release derived counts, code and fixed source hashes.
